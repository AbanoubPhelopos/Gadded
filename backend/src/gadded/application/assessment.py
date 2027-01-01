"""Presentation-independent orchestration of one assessment.

All calculations and decisions stay in the existing owned analytical modules.
The response contains aggregates of the optimized hourly match, plus a report
rendered from those same computed outputs. Saving is handled by ``saved_work``.
"""
from __future__ import annotations

import calendar
import os
from datetime import UTC, datetime
from uuid import uuid4

from gadded.contracts import AssessmentInput, ResultVersions
from gadded.application.feasibility import resolve_feasibility
from gadded.economics.finance import build_scenarios
from gadded.siting.gis import screen_site
from gadded.energy.load_ml import predict_load_ml
from gadded.energy.optimization import optimize_capacity
from gadded.application.explanation import EXPLANATION_PROMPT_VERSION
from gadded.regulatory.engine import build_context, evaluate_rules
from gadded.reporting.report import assemble_result, render_html
from gadded.economics.risk import RiskInputs, run_monte_carlo
from gadded.discovery.vendors import discover_vendors
from gadded.application.resources import get_resources
from gadded.core.constants import COVERAGE_NOTICE


def _find_vendors(ai: AssessmentInput, capacity_kw: float) -> tuple[list, list[str]]:
    """Search for source-supported EPC leads. Any failure is a warning, never an error."""
    if not (os.getenv("GEMINI_API_KEY") and os.getenv("GROQ_API_KEY")):
        return [], ["Live discovery requires both GEMINI_API_KEY and GROQ_API_KEY on the server."]
    try:
        from google import genai
        from openai import OpenAI

        return discover_vendors(
            ai.location.address or "10th of Ramadan City, Egypt", capacity_kw, ai.connectionModel,
            OpenAI(api_key=os.environ["GROQ_API_KEY"], base_url="https://api.groq.com/openai/v1",
                   timeout=60, max_retries=1),
            genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"timeout": 60000}),
            max_candidates=5,
        )
    except Exception:
        return [], ["Vendor search unavailable this run. Retry later."]


def run_assessment(ai: AssessmentInput, run_llm: bool = False) -> dict:
    """Execute one bounded demo assessment and serialize its presentation outputs."""
    resources = get_resources()
    a, weather, bundle = resources.assumptions, resources.weather, resources.load_model
    zones, corpus, rules = resources.zones, resources.regulatory_corpus, resources.regulatory_rules
    load = predict_load_ml(ai, weather.frame.index, bundle, a.number("reconciliation_tolerance_pct"))
    opt = optimize_capacity(ai, weather, load.series["load_kw"], a)
    rec = opt.recommendation
    row = opt.table.loc[rec.recommendedCapacityKw]
    financial = build_scenarios(
        rec.recommendedCapacityKw, row["year1_savings_egp"], a, ai.finance.preference,
    )
    risk = run_monte_carlo(
        RiskInputs(
            capacity_kw=rec.recommendedCapacityKw,
            year1_pv_savings_egp=row["year1_savings_egp"], capex_egp=row["capex_egp"],
            opex_egp=rec.recommendedCapacityKw * a.number("opex_per_kw_year_egp"),
        ), a, target_payback_years=ai.finance.targetPaybackYears,
        seed=int(a.number("monte_carlo_seed")), runs=int(a.number("monte_carlo_runs")),
    )
    gis = screen_site(ai.location.latitude, ai.location.longitude, zones)
    findings = evaluate_rules(build_context(
        ai.connectionModel, ai.site.ownershipStatus, {f.code for f in gis}, rec.recommendedCapacityKw,
    ), rules, corpus)
    vendors, vendor_warnings = [], ["Live vendor search was not requested for this run."]
    if run_llm:
        vendors, vendor_warnings = _find_vendors(ai, rec.recommendedCapacityKw)
    material = [w for w in load.result.warnings if "exceeds tolerance" in w or "empty archetype shape" in w]
    feasibility = resolve_feasibility(findings, gis, ai.site.ownershipStatus, material)
    result = assemble_result(
        run_id=f"run-{uuid4().hex[:12]}", assessment_id=ai.projectId, status=feasibility.status,
        technical=rec, financial=financial, risk=risk, gis_findings=gis,
        regulatory_findings=findings, vendors=vendors,
        warnings=[*load.result.warnings, COVERAGE_NOTICE, *vendor_warnings],
        versions=ResultVersions(code="gadded-react-0.3.0", assumptionSet=a.assumptionSet.id,
            loadModel=load.result.modelVersion, pvModel="pvlib-pvwatts-0.1.0",
            regulatoryPrompt=EXPLANATION_PROMPT_VERSION, vendorPrompt="vendor-discovery-0.1.0"),
    )
    generated = datetime.now(UTC).isoformat()
    monthly = [{"month": calendar.month_abbr[int(month)], "load": round(r.load_kw, 2),
                "pv": round(r.pv_kw, 2), "selfConsumed": round(r.self_kwh, 2)}
               for month, r in opt.best_match.monthly.iterrows()]
    daily = opt.best_match.hourly.groupby(opt.best_match.hourly.index.hour).mean()
    return {
        "input": ai.model_dump(mode="json"), "result": result.model_dump(mode="json"),
        "generatedAt": generated, "reasons": feasibility.reasons, "runLlm": run_llm,
        "monthlyEnergy": monthly,
        "dailyEnergy": [{"hour": f"{hour:02d}:00", "load": round(r.load_kw, 2), "pv": round(r.pv_kw, 2)}
                        for hour, r in daily.iterrows()],
        "candidates": opt.table.reset_index(drop=True).round(3).to_dict(orient="records"),
        "loadModel": load.result.model_dump(mode="json"), "assumptions": a.model_dump(mode="json"),
        "vendorWarnings": vendor_warnings,
        "reportHtml": render_html(result, ai.projectName, generated),
    }

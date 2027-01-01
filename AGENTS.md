# Gadded contributor instructions

1. Write all documentation, Markdown files, context, plans and decision records in clear English. Arabic is welcome in conversation. Preserve both application locales.
2. Prefer built-in functions and standard library APIs. Reuse existing dependencies next. If a specific capability is missing, choose and install a suitable maintained library before considering a custom implementation. Explain any necessary exception and keep project-specific rules explicit.
3. Link to the source of truth for contracts, configuration and implementation. Explain intent and constraints in prose. Include a short code example only when it teaches something a link cannot convey.

## Start here

Read the [index](context/README.md), [status](context/progress-tracker.md) and [scope](context/product/scope.md). Follow the [workflow](context/rules/workflow.md). Open the relevant [feature](context/features/README.md), its code and tests before editing. Historical records are background only.

| Task | Additional reading |
| --- | --- |
| New behavior or architecture | [Competition](context/product/competition-requirements.md), [architecture](context/architecture/overview.md), [plans](context/plans/README.md) |
| UI or translations | [Frontend](context/architecture/frontend.md), [conventions](context/rules/frontend.md), [design](context/rules/ui-ux.md) |
| API or storage | [Backend](context/rules/backend.md), [HTTP](context/architecture/api-contracts.md), [contracts](context/architecture/data-contracts.md), [security](context/rules/security.md) |
| Calculations or notebook | [Pipeline](context/architecture/assessment-pipeline.md), [assumptions](context/data/assumptions.md), [backend](context/rules/backend.md) |
| Models, regulations or vendors | [AI](context/ai/overview.md), [evidence](context/rules/ai-and-evidence.md), [sources](context/data/research-and-sources.md) |
| Cloud or providers | [Services](context/services/README.md), [security](context/rules/security.md) |
| Rules or documentation | [Documentation](context/rules/documentation.md), [workflow](context/rules/workflow.md) |

## Standing constraints

- Keep the Huawei competition scope. Preserve the shared Python engine, notebook, React pitch UI and earlier PDF. Do not add services or features outside the approved scope without user direction.
- Keep feasibility deterministic. Cite regulatory claims and source every vendor. Missing authoritative coverage yields `unknown`. Show Monte Carlo ranges. Distinguish ML from physics and finance. Each owner must be able to explain their module.
- Isolate each user's data. Keep secrets server-side. Run offline checks by default.
- Never run Prettier unless the user explicitly asks. Obtain explicit authorization before committing, pushing, provisioning resources or spending money.
- Update the relevant specification before changing scope, architecture or standards. Follow the [test guide](context/rules/testing.md), synchronize links, run `make check-context` and update [progress](context/progress-tracker.md) after each meaningful change. Report checks and gaps.

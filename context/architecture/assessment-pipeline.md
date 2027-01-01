# Assessment pipeline

Follow [the HTTP handler](../../backend/src/gadded/api/routes/assessments.py) into [run_assessment](../../backend/src/gadded/application/assessment.py).

1. Validate the request, demo limits and ownership of any project or uploaded file. Load [cached resources](../../backend/src/gadded/application/resources.py).
2. Predict hourly load, generate a unit PV profile and scale it for each candidate. Match load to production and choose the candidate with the highest project NPV.
3. Build scenarios and run seeded risk simulations from the selected candidate. Screen the site and evaluate cited rules using the chosen capacity.
4. Optionally find vendors. Resolve feasibility from regulatory findings, GIS, ownership and material load warnings. Vendor failures leave the verdict intact.
5. Assemble the typed result, chart aggregates, assumptions, versions and HTML. [Save](database.md) the run, snapshot and PDF. Return the saved identifiers.
6. A separate [explanation request](../features/ai-explanation.md) can enrich a saved run later.

The [notebook](../../gadded.ipynb) demonstrates individual stages directly. Its [retrieval path](../ai/regulatory-rag.md) differs from the API. See the [feature map](../features/README.md) for tests at each stage.

[Context index](../README.md)

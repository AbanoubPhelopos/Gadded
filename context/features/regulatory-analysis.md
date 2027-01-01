# Regulatory analysis

Evaluate connection model, ownership, site codes and selected capacity against the local rules. Match citation IDs to excerpts. Show findings, required documents and supporting evidence in the regulations view.

## Code

- [engine.py](../../backend/src/gadded/regulatory/engine.py)
- [rules.json](../../data/regulations/rules.json)
- [excerpts.json](../../data/regulations/excerpts.json)
- [Regulations.tsx](../../frontend/src/pages/Regulations.tsx)
- [Sources.tsx](../../frontend/src/components/assessment/Sources.tsx)

## Tests

Verify that every rule references existing excerpts. Flag missing evidence and distinguish paraphrased summaries from official text. Retrieval supports explanation and cannot set eligibility.

- [test_regulatory.py](../../backend/tests/unit/test_regulatory.py)
- [test_api.py](../../backend/tests/integration/test_api.py)

See the [feature map](README.md) and the [regulatory RAG](../ai/regulatory-rag.md) guide.

[Context index](../README.md)

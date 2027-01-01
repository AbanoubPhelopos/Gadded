# Bilingual explanation

Request an explanation for an owned saved assessment. The server combines selected facts with two retrieved excerpts, calls MaaS and stores the validated English and Arabic response separately. Later requests return the stored explanation.

## Code

- [explanation.py](../../backend/src/gadded/application/explanation.py)
- [engine.py](../../backend/src/gadded/regulatory/engine.py)
- [assessments.py](../../backend/src/gadded/api/routes/assessments.py)
- [database.py](../../backend/src/gadded/persistence/database.py)
- [api.ts](../../frontend/src/lib/api.ts)
- [store.tsx](../../frontend/src/state/store.tsx)
- [Report.tsx](../../frontend/src/pages/Report.tsx)

## Tests

Validate both language sections and reject unsupported numbers. The number check cannot verify every statement. After failed generation return 503 and leave the assessment usable.

- [test_cloud_features.py](../../backend/tests/unit/test_cloud_features.py)
- [test_saved_work.py](../../backend/tests/integration/test_saved_work.py)

See the [feature map](README.md) and the [regulatory RAG](../ai/regulatory-rag.md) guide.

[Context index](../README.md)

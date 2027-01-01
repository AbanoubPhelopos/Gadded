# Historical proposal for regulatory retrieval

The original proposal explored using Groq to score excerpts before generating a cited explanation in Streamlit and the notebook. It retained TF-IDF as the offline fallback and kept eligibility under deterministic rules. The proposed tests covered ranking, provider failure and offline execution.

The application has since moved to React. See the [current design](../../ai/regulatory-rag.md), [retrieval implementation](../../../backend/src/gadded/regulatory/engine.py), [notebook](../../../gadded.ipynb) and [tests](../../../backend/tests/unit/test_regulatory.py).

[Archive](../README.md) · [Context index](../../README.md)

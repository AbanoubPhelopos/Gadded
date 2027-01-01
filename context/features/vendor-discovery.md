# Vendor discovery

Enable runLlm when submitting the assessment. Groq searches using location, recommended size and connection model. Gemini extracts candidates from the search evidence. Present up to five leads with links and retrieval dates.

## Code

- [vendors.py](../../backend/src/gadded/discovery/vendors.py)
- [llm.py](../../backend/src/gadded/integrations/llm.py)
- [assessment.py](../../backend/src/gadded/application/assessment.py)
- [Vendors.tsx](../../frontend/src/pages/Vendors.tsx)

## Tests

Distinguish skipped search, missing credentials and failed search. Keep results available when search fails. Omit unsupported contacts and avoid quality rankings.

- [test_vendors.py](../../backend/tests/unit/test_vendors.py)
- [test_api.py](../../backend/tests/integration/test_api.py)

See the [feature map](README.md) and the [llm providers](../ai/llm-providers.md) guide.

[Context index](../README.md)

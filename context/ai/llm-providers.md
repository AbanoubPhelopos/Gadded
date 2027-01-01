# Language model call sites

| Trigger | Provider and payload | Failure behavior |
| --- | --- | --- |
| Assessment with vendor search | [Groq](../../backend/src/gadded/application/assessment.py) searches for EPC leads. [Gemini](../../backend/src/gadded/discovery/vendors.py) extracts structured fields from evidence. | Keep the assessment and expose warnings. |
| Explanation of a saved run | [Huawei MaaS](../../backend/src/gadded/application/explanation.py) receives the project name, selected figures, findings and excerpts. | Validate shape and numbers, retry once at the application level, then report unavailability. |
| Notebook regulatory demonstration | [Gemini adapter](../../backend/src/gadded/integrations/llm.py) scores excerpts and generates text when configured. | Local retrieval remains available without a key. |

The OpenAI-compatible client is a transport library. Check [environment settings](../services/environment.md) and the actual call site before changing models. Keep prompts versioned and use recorded or fake responses for normal tests.

[Context index](../README.md)

# Regulatory rules and retrieval

[The engine](../../backend/src/gadded/regulatory/engine.py) evaluates rule conditions against structured inputs and resolves citation IDs from the local corpus. This step works without model keys. Similarity scores do not determine which rules apply.

**Web.** On the Report page, [build_facts](../../backend/src/gadded/application/explanation.py) requests two excerpts without a model client. Retrieval uses TF-IDF cosine similarity. MaaS receives selected saved facts, citations and excerpts for a bilingual explanation.

**Notebook.** The [showcase](../../gadded.ipynb) can supply a Gemini client to score relevance and explain retrieved passages. Retrieval falls back to TF-IDF when the client is absent or scoring fails. The offline path skips live explanation.

When updating [sources](../data/research-and-sources.md), test both rule citations and retrieval independently. Review [grounding limits](../rules/ai-and-evidence.md).

[Context index](../README.md)

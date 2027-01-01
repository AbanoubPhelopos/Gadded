# Analytical methods

| Question | Method | What to inspect |
| --- | --- | --- |
| When does the factory use electricity? | K-means clustering and random forest classification | [Training and fallback](load-profile-ml.md) |
| What does a panel generate? | pvlib physics | [Weather and matching](../features/solar-generation.md) |
| Which size performs best? | Candidate search by NPV | [Optimization](../features/sizing-optimization.md) |
| How uncertain is the return? | Financial formulas and seeded Monte Carlo sampling | [Risk](../features/finance-and-risk.md) |
| What findings apply? | Versioned rules and citations | [Rules and retrieval](regulatory-rag.md) |
| Can the owner understand the findings and find installers? | Optional language models with evidence checks | [Providers](llm-providers.md) |

Use the [evaluation guide](evaluation.md) to explain what each test demonstrates. The [status resolver](../features/feasibility.md) remains deterministic.

[Context index](../README.md)

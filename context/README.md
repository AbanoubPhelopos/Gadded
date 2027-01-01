# Gadded project context

[Run the app](../README.md) · [Contributor instructions](../AGENTS.md) · [Current status](progress-tracker.md) · [Feature map](features/README.md)

Start with [scope](product/scope.md). For a change, open the feature page, follow its code and test links, then check the relevant rules. For a review, trace the [assessment pipeline](architecture/assessment-pipeline.md) or inspect the [service verification map](services/huawei-cloud.md).

| Topic | Guides |
| --- | --- |
| Product and competition | [Competition requirements](product/competition-requirements.md) · [Overview](product/overview.md) · [Scope](product/scope.md) · [Users and journeys](product/users-and-journeys.md) |
| Architecture | [API contracts](architecture/api-contracts.md) · [Assessment pipeline](architecture/assessment-pipeline.md) · [Backend](architecture/backend.md) · [Data contracts](architecture/data-contracts.md) · [Database](architecture/database.md) · [Frontend](architecture/frontend.md) · [Overview](architecture/overview.md) · [Repository map](architecture/repository-map.md) · [Tech stack](architecture/tech-stack.md) |
| Features | [Feature map](features/README.md) |
| AI and evaluation | [Evaluation](ai/evaluation.md) · [LLM providers](ai/llm-providers.md) · [Load profile ML](ai/load-profile-ml.md) · [Overview](ai/overview.md) · [Regulatory RAG](ai/regulatory-rag.md) |
| Services | [Service directory](services/README.md) |
| Reference data | [Assumptions](data/assumptions.md) · [Datasets](data/datasets.md) · [Research and sources](data/research-and-sources.md) |
| Development rules | [AI and evidence](rules/ai-and-evidence.md) · [Backend](rules/backend.md) · [Documentation](rules/documentation.md) · [Frontend](rules/frontend.md) · [Security](rules/security.md) · [Testing](rules/testing.md) · [UI and UX](rules/ui-ux.md) · [Workflow](rules/workflow.md) |
| Plans | [Plan history](plans/README.md) |
| Decisions | [Decision history](decisions/README.md) |
| Templates | [Decision](templates/decision.md) · [Feature](templates/feature.md) · [Implementation plan](templates/implementation-plan.md) |
| Archive | [Archive guide](archive/README.md) |

## Which source answers which question?

- The approved entry form and recorded user decisions define scope. See [pending verification](product/competition-requirements.md).
- Current code and tests describe behavior. The [repository map](architecture/repository-map.md) identifies the entry points. Record mismatches in the [backlog](plans/backlog.md).
- [Engineering rules](rules/workflow.md) govern changes. [Progress](progress-tracker.md) records what has actually been checked. Archived plans carry no current instructions.

The notebook and Python comments still use the original [architecture](architecture-context.md) and [contract](data-contracts.md) reference paths.

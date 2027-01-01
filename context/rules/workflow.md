# Working agreement

Follow the [standing instructions](../../AGENTS.md) on every task.

1. Identify the user outcome and acceptance criteria. Read the relevant feature and inspect its code, tests and current changes.
2. Check scope. For a change to behavior, architecture or standards, update the affected specification first. Use a [plan](../plans/README.md) when several components need coordination.
3. Prefer built-ins, then installed dependencies, then a maintained package for the specific behavior. Check compatibility, licensing, maintenance and size. Record dependencies in the owning manifest and update applicable lockfiles. Keep custom code for domain decisions or documented gaps.
4. Make the smallest coherent change. Preserve unrelated work. Follow the relevant [testing guide](testing.md) and investigate failures.
5. Synchronize [documentation](documentation.md), record progress and report what changed, what was verified and what remains open.

For a new standing rule, update the relevant guide and link it from AGENTS.md when it affects task selection or all work. Resolve conflicting instructions at the source.

[Context index](../README.md)

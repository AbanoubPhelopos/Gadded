# Maintaining the documentation

Write all Markdown, plans, context and documentation in idiomatic English. Arabic may be used in conversation and in localized application content.

Keep definitions in code. Link to the owning file and name the relevant symbol. Avoid copying model fields, function signatures, response payloads or configuration values into Markdown. A field-only change belongs in the implementation and its consumers. Update documentation when behavior, constraints, navigation or usage changes. Keep runnable setup commands and minimal examples only when they clarify a specific task.

- Give each topic one authoritative page. Link to definitions instead of copying schemas or dependency versions. Record discrepancies between implementation and intended scope in the [backlog](../plans/backlog.md).
- Use relative inline Markdown links with repository casing and forward slashes. Link whole files or directories. Add each page to the [index](../README.md) or a linked directory guide and include a return link.
- Use the [feature template](../templates/feature.md). Link actual source files under a Code heading and tests under a Tests heading. Update the [feature map](../features/README.md) in the same change.
- Keep the [status page](../progress-tracker.md) current. Record the date, outcome, verification and remaining work. Mark archived material as historical.
- Run [the checker](../../scripts/check_context.py) with `make check-context`. It checks local inline links, navigation, feature mappings and Arabic script. It skips external URLs and code samples when resolving links. Review prose, behavior and remote sources manually.

[Context index](../README.md)

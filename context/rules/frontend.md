# Frontend conventions

Use the [current React stack](../architecture/tech-stack.md) and strict TypeScript. Reuse shared controls, formatting functions and charts. Keep network requests in the client or store and reflect server contracts in typed responses. Leave financial and eligibility decisions in Python.

Use the existing locale provider and translation dictionary for complete messages. Avoid concatenating translated fragments. Preserve explicit loading, empty, failure and earlier-run states. Validate URLs before rendering external links.

Follow [interface guidance](ui-ux.md). Run the [relevant checks](testing.md). Prettier requires an explicit user request. Vue auto-import conventions do not apply to this React app.

[Context index](../README.md)

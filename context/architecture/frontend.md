# Web client

[App.tsx](../../frontend/src/App.tsx) waits for the store to resolve the session. Signed-out users see Login. The signed-in shell loads Overview at the root and lazy routes for technical, financial, site, regulations, vendors, report and projects.

[The store](../../frontend/src/state/store.tsx) separates editable inputs from the saved response, tracks project and upload IDs and requests explanations. [The client](../../frontend/src/lib/api.ts) handles requests and error details. Keep [response types](../../frontend/src/data/types.ts) aligned with the [HTTP contract](api-contracts.md).

[Locale state](../../frontend/src/state/locale.tsx) controls direction. [Styles](../../frontend/src/styles.css) and [shared components](../../frontend/src/components/ui/index.tsx) define the presentation. Follow [UI rules](../rules/ui-ux.md) and [render checks](../rules/testing.md).

[Context index](../README.md)

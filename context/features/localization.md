# Language and layout

Choose en-GB or ar-EG in the application shell. The locale provider updates document language and direction, translates English keys and stores the preference under gadded.locale when available. Format units, dates and currency consistently.

## Code

- [locale.tsx](../../frontend/src/state/locale.tsx)
- [translations.ts](../../frontend/src/lib/translations.ts)
- [format.ts](../../frontend/src/lib/format.ts)
- [AppShell.tsx](../../frontend/src/components/layout/AppShell.tsx)
- [styles.css](../../frontend/src/styles.css)

## Tests

Missing translations fall back to English. Test both layouts, keyboard navigation and narrow screens. Source evidence and downloaded reports stay in English.

- [render-check.tsx](../../frontend/scripts/render-check.tsx)

See the [feature map](README.md) and the [UI and UX](../rules/ui-ux.md) guide.

[Context index](../README.md)

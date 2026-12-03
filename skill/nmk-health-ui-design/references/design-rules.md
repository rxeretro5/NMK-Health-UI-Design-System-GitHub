# Design rules

- Use a teal hero, a clear title, quiet tinted work surfaces and purposeful emerald actions. Offer a semantic color and a text or icon cue for errors and completion.
- Choose `brand/logos/symbol.svg` for healthcare, `general-technology.svg` for a general app, `white.svg` for a dark tinted surface and portable PNG/ICO for platform APIs. Retain margin and aspect ratio. Follow the logo usage guide.
- Read `design_tokens/design_tokens.json` for semantic roles, sizing, typography and light/dark values. Use `onPrimary` for primary button text and `onDanger` for destructive action text. Prefer 4.5:1 contrast for body text. Target at least 3:1 for essential control outlines and focus against adjacent colors.
- Use Noto Sans Thai if installed, then platform fallback. Use Consolas with a Thai fallback for logs. Preserve Thai vowel and tone mark space and verify headings at 200% zoom.
- Use SVG with a 24×24 viewBox and 1.75 stroke. Pick icons by meaning from the manifest. Use 16/20/24 px for standard actions, 32/48 px for prominent visuals. Add accessible names to icon-only controls.
- Use 4 px spacing increments, a 16 px card radius, 40 px standard web controls and a 12-column desktop design grid. Prefer flexible controls and stack at 760 px. Preserve resize behavior and native DPI scaling.
- Use application headers, cards, tabs, forms, data tables, empty states and a log only where they serve the task. Represent hover, press, focus, disabled and progress independently. Keep confirmation/undo for sensitive actions already part of the flow.
- Use `assets/backgrounds/healthcare-header.svg` or `technology-header.svg` according to the application. Keep titles as text, and use a dark opaque backing where color contrast varies.


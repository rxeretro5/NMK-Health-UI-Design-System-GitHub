---
name: nmk-health-ui-design
description: Apply the NMK Health UI Design System to Thai and English healthcare, data and administrative apps. Use when designing, rebranding, building or reviewing interfaces with Qt, Tkinter, CustomTkinter or offline web assets, especially when preserving the existing application's business logic.
---

# NMK Health UI Design

1. Locate the extracted kit in the workspace. Look for `VERSION.txt`, `design_tokens/design_tokens.json` and `assets/icons/manifest.json`. Accept a kit path provided by the user. If needed, open the references for selection and integration details.
2. Identify the application's existing entry point, UI framework, event handlers, data contracts and current validation. Choose the closest template under `templates/`. Keep existing handlers, validation, data operations and persistence wired to their existing contracts.
3. Apply brand and visual rules from [Design rules](references/design-rules.md). Use the central tokens, select assets by function and keep the application name separate from the header background.
4. Integrate with the primary framework already in use. Follow [Integration and QA](references/integration.md) for copying or referencing resources and for verification. Drive the work with synthetic fixtures, check behavior before and after, and report tests actually run.
5. Deliver changes through the normal application entry point. Verify light and dark states, focus by keyboard, content at narrow and wide layouts, Thai text and portable paths. Preserve the user's project structure and data behavior.

## Example prompts

- Apply NMK Health UI to my PySide6 import app. Use the data import template and retain the current validation and database routines.
- Build an offline report viewer using NMK Health UI, a neutral technology banner and sample data. Make the program name configurable.
- Review this Tkinter window against the NMK color and accessibility rules. Test the current keyboard flow and suggest the smallest visual changes.


## V1.1

Read [Premium V1.1 workflow](references/premium-v1.1.md) for the premium import shell, Qt component API, artwork, presets, offline editor/exporter and UI migration. When only V1.0 is available, apply the base workflow above.

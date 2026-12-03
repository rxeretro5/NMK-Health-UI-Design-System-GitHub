# Premium V1.1 workflow

1. Detect the kit's version from VERSION.txt. In V1.0 continue with the base rules. In V1.1 open `components/PREMIUM.md` and `documentation/v1.1-th.md`.
2. For dense Windows data apps, start from `templates/premium_desktop/main.py`. Reuse the public imports in `themes.pyside6.premium`. Select original header artwork from `assets/premium/backgrounds` by application domain and keep the name and logo in configuration.
3. Use `PresetTheme` or the paired QSS/CSS in `themes/presets`. Preserve the base tokens for legacy consumers. When the user supplies custom tokens, verify the paired foreground and background and focus indicators in both modes.
4. Use the offline editor and exporter via the Showcase. Preserve relative paths and both license notices in transferable asset packs. Use the searchable component gallery to copy examples.
5. For existing Python apps, follow `examples/legacy_migration.py`. Theme and replace the view while reusing its original controller, database operations, callbacks, validation and persistence. Confirm that keyboard and click routes both trigger the existing actions.
6. Test normal entry points at 1280×720, 1366×768 and 1920×1080, and under Windows scaling. Check Thai line height, clipping and focus. Use the runtime QA scripts when dependencies are present. Ask before installing dependencies if the user required permission.


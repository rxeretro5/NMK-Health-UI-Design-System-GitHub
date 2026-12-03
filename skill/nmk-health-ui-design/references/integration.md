# Framework integration and QA

| Framework | Reuse |
| --- | --- |
| PySide6 | Use `themes/pyside6/managers.py`, `ui.py` and generated QSS. Import `AppConfig` for brand names. Qt6 manages device-independent pixels. |
| PyQt6 | Use `themes/pyqt6/demo.py` as the adapter example. Select the binding before importing any shared Qt files. |
| Tkinter | Call `apply_theme(root, mode)` from the ttk demo and use registered styles. Use PNG for raster icons. Clam does not reproduce CSS shadows. |
| CustomTkinter | Pass `nmk-theme.json` to `set_default_color_theme` before creating widgets. Ribbon and native Treeview need separate treatment. With new widget types, add their CustomTkinter theme entries. |
| Web | Link `themes/web/components.css` and `theme.js` from a local path. Use classes and CSS custom properties and give interactive components native HTML semantics. |

1. Snapshot current tests or record the main flows. Trace button slots, event callbacks and data contracts. Introduce an adapter when a new visual component requires a different signal shape.
2. Copy only resources and dependencies that the selected components use. Keep relative paths using `Path(__file__)` or document-relative URLs. Do not link CDN dependencies for offline usage.
3. Migrate one view at a time while rerunning its behavioral cases. Verify minimum size, 1280×720 and 1920×1080, keyboard order, high DPI, both themes and Thai characters.
4. Exercise empty and loading views and validation failures. Compare test results before and after. Add no real personal or health data to screenshots or examples.
5. Keep the project-library copy independent of any personal or system skill installation. See the kit's guide for manually installing a project copy.


# Component reference

| Group | Web entry point | Qt / native entry point |
| --- | --- | --- |
| Application header, navigation, sidebar and tab menu | `.app-header`, `.top`, `.side-nav`, `.tabs` | `Banner`, QToolBar, QListWidget, QTabWidget |
| Primary, secondary, outline, danger and icon buttons | `.btn`, `.primary`, `.secondary`, `.danger`, `.icon` | `ui.button` with tone and optional icon |
| Split button and dropdown | `.split`, `details.inline`, `.popover` | QToolButton.MenuButtonPopup and QMenu |
| Text, search, combo and date | `.field` with input/search, select, date | QLineEdit, QComboBox, QDateEdit |
| Checkbox, radio, switch | native inputs, `.switch` | QCheckBox and QRadioButton, QToolButton checkable |
| Card, KPI, badge, alert | `.card`, `.stat`, `.badge`, `.alert` | `ui.card`, `ui.status` and QLabel |
| Tooltip, notification, toast | `title` supplement, `role=status`, `NMK.toast` | setToolTip, QStatusBar or application notification adapter |
| Dialog and confirmation | native dialog and form method dialog | QDialog and QMessageBox |
| Progress, loading | progress and `.spinner` | QProgressBar with 0..0 for indeterminate |
| File drop/list and data table | `.drop`, ul and `.table-scroll` | `DropZone`, QListWidget and `DataTable` |
| Pagination, chart, console | native buttons/output, chart example and `.console` | controls and model page state, `ui.chart`, `ui.log_console` |
| Status bar, empty state and settings | `.statusbar`, illustration, labeled controls | QStatusBar, QLabel/illustration, scoped input group |

Use the Showcase to inspect the live examples. Set `aria-busy` while work runs and use a disabled trigger if reentry is unsafe. Use `aria-invalid` and a linked error message for invalid fields. For success and error messages add short text next to the cue. In Qt, use dynamic properties such as `kind` or `invalid`. If a property changes after display, unpolish and polish the affected widget. Maintain keyboard focus indicators and include the readable state name. In Tk and CustomTkinter use native focus and event callbacks as supported by the widget.

The shared grid has 12 design columns with 16 px gaps. Web galleries and columns adapt automatically, and the Showcase sidebar stacks at 760 px. Use lengths in device-independent pixels for Qt and the platform DPI scaling. Avoid fixed content widths for Thai labels. Allocate room for taller glyphs and long table values.


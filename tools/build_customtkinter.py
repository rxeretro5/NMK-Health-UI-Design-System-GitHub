"""Export the paired CustomTkinter widget theme from shared semantic colors."""
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
palette = json.loads((root/"design_tokens/design_tokens.json").read_text(encoding="utf-8"))["modes"]
def pair(token):
    return [palette[mode][token] for mode in ("light","dark")]

theme={
    "CTk": {"fg_color":pair("background")},
    "CTkToplevel": {"fg_color":pair("background")},
    "CTkFrame": {"corner_radius":16,"border_width":1,"fg_color":pair("surface"),"top_fg_color":pair("surfaceTint"),"border_color":pair("border")},
    "CTkLabel": {"corner_radius":0,"fg_color":"transparent","text_color":pair("textPrimary")},
    "CTkButton": {"corner_radius":8,"border_width":0,"border_spacing":2,"fg_color":pair("primary"),"hover_color":pair("hover"),"border_color":pair("borderStrong"),"text_color":pair("onPrimary"),"text_color_disabled":pair("textMuted")},
    "CTkEntry": {"corner_radius":8,"border_width":1,"fg_color":pair("surface"),"border_color":pair("borderStrong"),"text_color":pair("textPrimary"),"placeholder_text_color":pair("textMuted")},
    "CTkSwitch": {"corner_radius":1000,"border_width":3,"button_length":0,"fg_color":pair("disabled"),"progress_color":pair("primary"),"button_color":pair("surface"),"button_hover_color":pair("surfaceTint"),"text_color":pair("textPrimary"),"text_color_disabled":pair("textMuted")},
    "CTkProgressBar": {"corner_radius":1000,"border_width":0,"fg_color":pair("disabled"),"progress_color":pair("primary"),"border_color":pair("border")},
    "CTkCheckBox": {"corner_radius":5,"border_width":2,"fg_color":pair("primary"),"border_color":pair("borderStrong"),"hover_color":pair("hover"),"checkmark_color":pair("onPrimary"),"text_color":pair("textPrimary"),"text_color_disabled":pair("textMuted")},
    "CTkFont": {"Windows":{"family":"Tahoma","size":14,"weight":"normal"},"macOS":{"family":"Arial","size":14,"weight":"normal"},"Linux":{"family":"DejaVu Sans","size":14,"weight":"normal"}}
}
(root/"themes/customtkinter/nmk-theme.json").write_text(json.dumps(theme,indent=2)+"\n",encoding="utf-8")


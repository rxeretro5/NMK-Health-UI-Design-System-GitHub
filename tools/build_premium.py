"""Create the offline asset index and render paired preset files."""
import base64
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def write(path, source):
    output = ROOT/path
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(source, encoding="utf-8")

def kebab(key):
    return re.sub(r"[A-Z]", lambda match: "-" + match[0].lower(), key)

def build_presets(book, tokens):
    base=(ROOT/"themes/pyside6/theme.qss.in").read_text(encoding="utf-8")
    extra=(ROOT/"themes/pyside6/premium/rules.qss.in").read_text(encoding="utf-8")
    for name, preset in book.items():
        css = []
        for mode, colors in tokens["modes"].items():
            palette={**colors, **preset["modes"][mode]}
            qss=re.sub(r"@([a-zA-Z]+)@",lambda m:palette[m[1]],base+"\n"+extra)
            write(f"themes/presets/{name}/{mode}.qss",qss)
            selector=':root,[data-theme="light"]' if mode=="light" else '[data-theme="dark"]'
            css.append(selector+"{\n"+"\n".join(f"  --{kebab(key)}:{value};" for key,value in palette.items())+"\n}")
        write(f"themes/presets/{name}/variables.css","\n\n".join(css)+"\n")
    write("showcase/presets.js","window.NMK_PRESETS = "+json.dumps(book)+";\n")

def build_pack(book):
    items=[]
    licenses=["LICENSES/NOTICE.md","LICENSES/PREMIUM.md"]

    def add(kind, path, name=None, files=None):
        items.append({"kind":kind,"id":path,"path":path,"name":name or Path(path).name,
                      "files":files if files is not None else [path]})

    logos=sorted((ROOT/"brand/logos").glob("*.svg"))
    for file in logos:
        add("logo",file.relative_to(ROOT).as_posix(),file.stem,
            [file.relative_to(ROOT).as_posix(),file.with_suffix(".png").relative_to(ROOT).as_posix(),
             "brand/brand_guidelines/logo-usage.md"])
    add("logo", "brand/app_icons/nmk-health.ico")
    for row in load("assets/icons/manifest.json"):
        add("icon",row["path"],row["name"])
    for folder in ("assets/backgrounds","assets/illustrations","assets/patterns",
                   "assets/premium/backgrounds","assets/premium/illustrations"):
        for file in sorted((ROOT/folder).glob("*.svg")):
            add("background",file.relative_to(ROOT).as_posix(),folder.split("/")[-2]+" / "+file.stem)
    for name,preset in book.items():
        folder=f"themes/presets/{name}"
        add("theme",folder,preset["name"],
            [f"{folder}/{asset}" for asset in ("light.qss","dark.qss","variables.css")]
            +["themes/web/components.css","design_tokens/variables.css","design_tokens/presets.json",
              "assets/patterns/abstract-wave.svg"])

    common=["themes/pyside6/binding.py","themes/pyside6/managers.py","themes/pyside6/ui.py",
            "themes/pyside6/light.qss","themes/pyside6/dark.qss","themes/pyside6/theme.qss.in",
            "design_tokens/colors.py","design_tokens/design_tokens.json","design_tokens/presets.json",
            "requirements-pyside6.txt"]
    exposed=["__init__.py","chrome.py","files.py","header.py","theme.py","rules.qss.in"]
    library=common+["themes/pyside6/premium/"+part for part in exposed]+[
        "assets/premium/backgrounds/healthcare.svg","assets/premium/illustrations/import.svg","brand/logos/symbol.svg",
        "assets/icons/general/copy.svg","assets/icons/geography/person.svg","components/PREMIUM.md"]
    groups={
        "Window controls · 5 classes":("chrome.py",[]),
        "Application header":("header.py",[]),
        "Import controls · 4 classes":("files.py",[]),
        "Premium desktop demo":("window.py",["themes/pyside6/premium/model.py","templates/premium_desktop/main.py",
            "brand/app_icons/nmk-health.ico"]+[row["path"] for row in load("assets/icons/manifest.json")
                                             if row["group"] in {"database","files","geography","general","analytics","status"}]),
    }
    for label,(name,extra) in groups.items():
        file=f"themes/pyside6/premium/{name}"
        add("component",file,label,sorted(set([file,*library,*extra])))
    paths=sorted(set(licenses + [file for item in items for file in item["files"]]))
    contents={file:base64.b64encode((ROOT/file).read_bytes()).decode("ascii") for file in paths}
    write("showcase/tools/pack-data.js","window.NMK_PACK = "+json.dumps(
        {"items":items,"contents":contents,"license":licenses}, separators=(",",":"))+";\n")

if __name__ == "__main__":
    book=load("design_tokens/presets.json")
    build_presets(book,load("design_tokens/design_tokens.json"))
    build_pack(book)


"""Validate the complete NMK design kit with Python's standard library."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
import argparse
import ast
import hashlib
import importlib.util
import json
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
ICON_BOX = "0 0 24 24"
PNG = b"\x89PNG\r\n\x1a\n"
SVG = "{http://www.w3.org/2000/svg}"

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.links.add(value)
            if key == "id" and value:
                self.ids.add(value)

def read(file):
    return file.read_text(encoding="utf-8")

def parsed(file):
    parser = LinkParser()
    parser.feed(read(file))
    return parser

def ratio(a,b):
    def luminance(hex_color):
        r, g, b = [v/255 for v in bytes.fromhex(hex_color.lstrip("#"))]
        linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in (r,g,b)]
        return sum(v*coefficient for v,coefficient in zip(linear,(.2126,.7152,.0722)))
    low, high = sorted((luminance(a),luminance(b)))
    return (high+.05)/(low+.05)

def geometry(node):
    return (node.tag, tuple(sorted(node.attrib.items())), tuple(geometry(child) for child in node if child.tag != SVG+"title"))

def png_dimensions(path):
    source = path.read_bytes()
    assert source[:8] == PNG and source[12:16] == b"IHDR", path
    return struct.unpack_from(">II",source,16)

def token_checks():
    data=json.loads(read(ROOT/"design_tokens/design_tokens.json"))
    display=json.loads(read(ROOT/"design_tokens/colors.json"))
    css=read(ROOT/"design_tokens/variables.css")
    ctk=json.loads(read(ROOT/"themes/customtkinter/nmk-theme.json"))
    token_js=read(ROOT/"showcase/token-data.js").split(" = ",1)[-1].strip().rstrip(";")
    assert json.loads(token_js)==data
    pairs = [
        ("textPrimary","background",4.5), ("textPrimary","surface",4.5),
        ("textSecondary","surface",4.5), ("textMuted","surface",4.5),
        ("textMuted","background",4.5), ("onPrimary","primary",4.5),
        ("onPrimary","hover",4.5), ("onPrimary","active",4.5),
        ("onDanger","danger",4.5), ("success","selection",4.5),
        ("warning","warningSoft",4.5), ("information","accentSoft",4.5),
        ("danger","dangerSoft",4.5), ("consoleText","console",4.5),
        ("textPrimary","selection",4.5), ("focus","surface",3),
        ("focus","background",3), ("borderStrong","surface",3)
    ]
    for mode,colors in data["modes"].items():
        min_text=(100,None)
        min_ui=(100,None)
        qss=read(ROOT/f"themes/pyside6/{mode}.qss")
        assert not re.search(r"@[a-zA-Z]+@",qss)
        for key,value in colors.items():
            assert display["modes"][mode][key]=={"hex":value,"rgb":list(bytes.fromhex(value[1:]))}
            kebab=re.sub(r"[A-Z]",lambda m:"-"+m[0].lower(),key)
            assert f"--{kebab}:{value};" in css, (mode,key)
        for front,back,threshold in pairs:
            value = ratio(colors[front],colors[back])
            if threshold==4.5 and value<min_text[0]:
                min_text=(value,(front,back))
            if threshold==3 and value<min_ui[0]:
                min_ui=(value,(front,back))
            assert value>=threshold,(mode,front,back,round(value,2),threshold)
        print(f"{mode}: minimum tested text {min_text[0]:.2f}:1 {min_text[1]}, control {min_ui[0]:.2f}:1 {min_ui[1]}")
    assert ctk["CTkButton"]["fg_color"]==[data["modes"][mode]["primary"] for mode in ("light","dark")]

def links_check():
    documents = {file:parsed(file) for file in ROOT.rglob("*.html")}
    for file, document in documents.items():
        for link in document.links:
            url=urlsplit(link)
            if url.scheme or url.netloc:
                assert file.name=="guide-th.html" and url.scheme=="https", (file,link)
                continue
            dest = (file.parent/unquote(url.path)).resolve() if url.path else file
            assert dest.is_relative_to(ROOT) and dest.exists(),(file.relative_to(ROOT),link)
            if url.fragment and dest in documents:
                assert url.fragment in documents[dest].ids,(file.relative_to(ROOT),link)
    for file in ROOT.rglob("*.css"):
        for path in re.findall(r"(?:url\(|@import url\()['\"]?([^'\"\)]+)",read(file)):
            assert (file.parent/path).is_file(), (file,path)
    print(f"Links validated in {len(documents)} HTML documents and local stylesheets.")

def icon_checks():
    records=json.loads(read(ROOT/"assets/icons/manifest.json"))
    assert len({item["name"] for item in records})==len(records)
    contents={item["path"] for item in records}
    actual={file.relative_to(ROOT).as_posix() for file in (ROOT/"assets/icons").rglob("*.svg")}
    assert actual==contents, (actual-contents,contents-actual)
    seen={}
    for item in records:
        elem=ElementTree.parse(ROOT/item["path"]).getroot()
        assert elem.get("viewBox")==ICON_BOX, item["name"]
        assert (elem.get("fill")=="currentColor" if item["style"]=="filled" else elem.get("stroke")=="currentColor"),item
        value=geometry(elem)
        assert value not in seen, (item["name"],seen.get(value))
        seen[value]=item["name"]
    count=sum(item["style"]=="outline" for item in records)
    assert count>=150
    print(f"{count} unique outline icons, {len(records)-count} filled variants, {len(set(i['group'] for i in records))} categories.")
    table=read(ROOT/"showcase/icon-data.js")
    definitions,source=table.strip().split(";\n",1)
    assert json.loads(definitions.split(" = ",1)[1])==records
    registered=json.loads(source.split(" = ",1)[1].removesuffix(";"))
    assert all(registered[i["name"]]==read(ROOT/i["path"]) for i in records)

def ico_check():
    expected=[16,24,32,48,64,128,256]
    blob=(ROOT/"brand/app_icons/nmk-health.ico").read_bytes()
    assert struct.unpack_from("<HHH",blob)==(0,1,len(expected))
    for i,size in enumerate(expected):
        width,height,_,_,planes,depth,byte_count,offset=struct.unpack_from("<BBBBHHII",blob,6+16*i)
        assert (width or 256,height or 256,planes,depth)==(size,size,1,32)
        assert offset+byte_count<=len(blob) and blob[offset:offset+8]==PNG
        assert struct.unpack_from(">II",blob,offset+16)==(size,size)
    print("Windows ICO: 16, 24, 32, 48, 64, 128, 256 px.")

def checks():
    for file in ROOT.rglob("*.py"):
        ast.parse(read(file),filename=str(file))
    for file in ROOT.rglob("*.json"):
        json.loads(read(file))
    for file in ROOT.rglob("*.svg"):
        assert ElementTree.parse(file).getroot().tag==SVG+"svg",file
    for file in ROOT.rglob("*.png"):
        assert min(png_dimensions(file))>0
    logos=ROOT/"brand/logos"
    assert len(list(logos.glob("*.svg")))==10 and all((logos/(p.stem+".png")).exists() for p in logos.glob("*.svg"))
    templates=json.loads(read(ROOT/"templates/catalog.json"))
    assert len(templates)==10
    for config in templates:
        assert (ROOT/"templates"/config["id"]/"main.py").is_file()
        assert (ROOT/"templates"/config["id"]/"index.html").is_file()
        assert (ROOT/f"assets/backgrounds/{config['bg']}.svg").is_file()
        assert (ROOT/f"assets/icons/{config['icon']}.svg").is_file()
    token_checks()
    icon_checks()
    ico_check()
    links_check()
    skill=ROOT/"skill/nmk-health-ui-design/SKILL.md"
    assert read(skill).startswith("---\nname: nmk-health-ui-design\ndescription: ")
    for ref in re.findall(r"\]\((references/[^)]+)\)",read(skill)):
        assert (skill.parent/ref).is_file()
    assert (ROOT/"documentation/guide-th.pdf").read_bytes()[:5]==b"%PDF-"
    for dependency in ("PySide6","PyQt6","tkinter","customtkinter"):
        available=importlib.util.find_spec(dependency) is not None
        print(f"Dependency discoverable: {dependency} = {available}. Runtime test is separate.")
    print("Static assets, XML, PNG, ICO, JSON, Python syntax, template paths, skill and colors passed.")

def create_manifest():
    base=ROOT/"assets/asset-manifest.json"
    files=[]
    for folder in ("assets","brand","design_tokens"):
        for file in sorted((ROOT/folder).rglob("*")):
            if file.is_file() and file!=base and "__pycache__" not in file.parts:
                content=file.read_bytes()
                files.append({"path":file.relative_to(ROOT).as_posix(),"bytes":len(content),"sha256":hashlib.sha256(content).hexdigest()})
    base.write_text(json.dumps(files,indent=2)+"\n",encoding="utf-8")
    print(f"Generated asset manifest for {len(files)} files.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-manifest",action="store_true")
    args=parser.parse_args()
    checks()
    if args.write_manifest:
        create_manifest()


"""Confirm V1.1 model logic, preset contrast and exported ZIP bytes."""
from pathlib import Path
import json
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from examples.legacy_migration import ExistingController, ExistingRepository
from validate import ratio

def fixture_queue():
    # The dependency-free queue can be used by non-Qt callers.
    import runpy
    return runpy.run_path(str(ROOT/"themes/pyside6/premium/model.py"))["ImportQueue"]()

class FakeLabel:
    def __init__(self, value=""):
        self.value=value

    def text(self):
        return self.value

    def setText(self,value):
        self.value=value

    def clear(self):
        self.value=""

class PremiumChecks(unittest.TestCase):
    def test_queue_deduplicates_and_filters(self):
        queue=fixture_queue()
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"แฟ้ม.zip"
            ignore=Path(folder)/"omit.txt"
            path.write_bytes(b"data")
            ignore.write_bytes(b"data")
            self.assertEqual(queue.add([path,path,ignore]),1)
            self.assertEqual(queue.rows(),[["แฟ้ม.zip","ZIP","4 bytes","รอตรวจสอบ"]])
            queue.pending()[0][3]="เสร็จ (จำลอง)"
            self.assertFalse(queue.pending())
            queue.remove([0])
            self.assertEqual(queue.rows(),[])

    def test_existing_handler_and_sqlite(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=ExistingRepository(Path(folder)/"test.sqlite")
            try:
                controller=ExistingController(repo)
                controller.title_field=FakeLabel(" ")
                controller.status_widget=FakeLabel()
                controller.on_save()
                self.assertEqual(repo.titles(),[])
                controller.title_field.setText("รายงานภาษาไทย")
                controller.on_save()
                self.assertEqual(repo.titles(),["รายงานภาษาไทย"])
                self.assertEqual(controller.title_field.text(),"")
            finally:
                repo.connection.close()

    def test_presets(self):
        base=json.loads((ROOT/"design_tokens/design_tokens.json").read_text(encoding="utf-8"))
        book=json.loads((ROOT/"design_tokens/presets.json").read_text(encoding="utf-8"))
        self.assertEqual(len(book),6)
        for name,preset in book.items():
            for mode,colors in base["modes"].items():
                with self.subTest(name=name,mode=mode):
                    merged={**colors,**preset["modes"][mode]}
                    for role in ("primary","hover","active"):
                        self.assertGreaterEqual(ratio(merged[role],merged["onPrimary"]),4.5)
                    self.assertGreaterEqual(ratio(merged["selection"],merged["textPrimary"]),4.5)
                    qss=(ROOT/f"themes/presets/{name}/{mode}.qss").read_text(encoding="utf-8")
                    self.assertIn(merged["primary"],qss)
                    self.assertNotIn("@primary@",qss)
            self.assertIn('[data-theme="dark"]',(ROOT/f"themes/presets/{name}/variables.css").read_text(encoding="utf-8"))

def check_pack(file):
    with ZipFile(file) as archive:
        assert archive.testzip() is None
        manifest=json.loads(archive.read("asset-pack-manifest.json"))
        assert len(archive.namelist())==len(set(archive.namelist()))
        assert set(archive.namelist())==set(manifest["files"]+["asset-pack-manifest.json"])
        required={"LICENSES/NOTICE.md","LICENSES/PREMIUM.md","brand/logos/symbol.svg","brand/logos/symbol.png",
                  "assets/icons/database/database-check.svg","assets/premium/backgrounds/healthcare.svg",
                  "themes/presets/ocean-blue/dark.qss","themes/pyside6/premium/window.py",
                  "assets/patterns/abstract-wave.svg","templates/premium_desktop/main.py"}
        assert required.issubset(manifest["files"]),required-set(manifest["files"])
        assert "themes/presets/modern-teal/dark.qss" not in manifest["files"]
        for name in manifest["files"]:
            assert archive.read(name)==(ROOT/name).read_bytes(),name
        print(f"Asset ZIP: {len(archive.namelist())} unique CRC-verified files, all bytes match.")

if __name__=="__main__":
    if len(sys.argv)>1:
        check_pack(sys.argv.pop(1))
    unittest.main()


"""Exercise the data layer without opening a GUI."""
from pathlib import Path
import csv
import json
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from themes.pyside6 import sample_data

class SampleDataTest(unittest.TestCase):
    def test_search_casefold_and_thai(self):
        rows = sample_data.template("search")["rows"]
        self.assertEqual(sample_data.search(rows, "  demo-02 "), [rows[1]])
        self.assertEqual(sample_data.search(rows, "เขตใต้"), [rows[2]])
        self.assertEqual(sample_data.search(rows, "missing"), [])

    def test_file_metadata_and_export(self):
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            supported = temp / "ทะเบียน.csv"
            supported.write_text("x,y", encoding="utf-8")
            ignored = temp / "skip.txt"
            ignored.write_text("data", encoding="utf-8")
            result = []
            self.assertEqual(sample_data.add_files(result, [supported, ignored, temp / "missing.zip"]), 1)
            self.assertEqual(result, [["ทะเบียน.csv", "รอดำเนินการ", "3 bytes"]])
            headers = ["ชื่อ", "จำนวน"]
            rows = [["รายการ, ทดสอบ", 1]]
            path = temp / "out.csv"
            sample_data.write_export(path, "CSV", headers, rows)
            with path.open(encoding="utf-8-sig", newline="") as stream:
                self.assertEqual(list(csv.reader(stream)), [headers, [rows[0][0], "1"]])
            path = temp / "out.json"
            sample_data.write_export(path, "JSON", headers, rows)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), {"columns": headers, "rows": rows})

if __name__ == "__main__":
    unittest.main()


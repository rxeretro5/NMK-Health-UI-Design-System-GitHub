"""Sample data operations. No UI dependencies."""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[2]
CATALOG = json.loads((ROOT / "templates/catalog.json").read_text(encoding="utf-8"))

def template(key):
    return next(config for config in CATALOG if config["id"] == key)

def add_files(rows, files):
    added = 0
    for entry in files:
        file = Path(entry)
        if file.suffix.lower() not in {".zip", ".csv", ".json"}:
            continue
        try:
            if file.is_file():
                rows.append([file.name, "รอดำเนินการ", f"{file.stat().st_size:,} bytes"])
                added += 1
        except OSError:
            continue
    return added

def search(rows, query):
    query = query.strip().casefold()
    return [row for row in rows if query in " ".join(map(str,row)).casefold()]

def write_export(file, kind, headers, rows):
    path = Path(file)
    if kind == "JSON":
        path.write_text(json.dumps({"columns": headers, "rows": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        with path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(headers)
            writer.writerows(rows)


"""In-memory file queue. The demo never reads or updates database contents."""
from pathlib import Path

class ImportQueue:
    formats = {".zip", ".csv", ".json"}

    def __init__(self):
        self.entries = []

    def add(self, paths):
        known = {entry[0] for entry in self.entries}
        added = 0
        for path in paths:
            file = Path(path)
            try:
                file = file.resolve(strict=True)
                if file in known or file.suffix.lower() not in self.formats or not file.is_file():
                    continue
                size = file.stat().st_size
            except (OSError, RuntimeError):
                continue
            self.entries.append([file, file.suffix[1:].upper(), f"{size:,} bytes", "รอตรวจสอบ"])
            known.add(file)
            added += 1
        return added

    def rows(self):
        return [[file.name, kind, size, state] for file, kind, size, state in self.entries]

    def remove(self, indices):
        selected = set(indices)
        self.entries[:] = [entry for i, entry in enumerate(self.entries) if i not in selected]

    def pending(self):
        return [entry for entry in self.entries if entry[3] == "รอตรวจสอบ"]


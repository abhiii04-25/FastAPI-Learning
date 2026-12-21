"""Load student records from the repository's JSON data file."""

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parents[2] / "students.json"


def load_students() -> dict[str, dict[str, Any]]:
    """Return student records keyed by their student ID."""
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)

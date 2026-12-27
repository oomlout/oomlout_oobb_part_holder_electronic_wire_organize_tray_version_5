"""Select helpers from the project's source definitions, even before a build."""
from pathlib import Path

from part_details import build_part_id, load_definitions

ROOT = Path(__file__).resolve().parents[1]


def catalogue(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    ddict_parts = []
    for part in load_definitions(root):
        ddict_parts.append(dict(part, id=build_part_id(part)))
    return ddict_parts


def lookup(part_id):
    for part in catalogue():
        if part["id"] == part_id:
            return part
    raise ValueError(f"Unknown part {part_id}")

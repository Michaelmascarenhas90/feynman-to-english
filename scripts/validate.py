"""Validate Agent Skills metadata and portable progress (no network)."""
import json
import re
import sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "feynman-to-english"
ASSETS = SKILL / "assets"

# Fail closed if a required format checker dependency is missing.
FORMATS = FormatChecker(formats=["date", "date-time"])

def validate_progress(data):
    schema = json.loads((ASSETS / "progress.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FORMATS).validate(data)
    state = data["learning_state"]
    ids = [c["id"] for c in state["concepts"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate concept IDs")
    queue = state["review_queue"]
    targets = [r["concept_id"] for r in queue]
    if len(targets) != len(set(targets)) or not set(targets).issubset(ids):
        raise ValueError("Duplicate or unknown review concept")
    if any(r["due_date"] is None and r["due_session"] is None for r in queue):
        raise ValueError("Review requires a date or session")
    if any(e["concept_id"] not in ids for e in state["recurring_errors"]):
        raise ValueError("Unknown error concept")

def validate_skill(path=SKILL):
    content = (path / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)(.*)\Z", content, re.S)
    if not match or not match[2].strip():
        raise ValueError("Missing frontmatter or instructions")
    metadata = yaml.safe_load(match[1])
    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    if not isinstance(metadata, dict) or set(metadata) - allowed:
        raise ValueError("Invalid frontmatter fields")
    name = metadata.get("name")
    if not isinstance(name, str) or name != path.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid skill name")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("Invalid description")
    for key in ("license", "compatibility", "allowed-tools"):
        if key in metadata and (not isinstance(metadata[key], str) or not metadata[key].strip()):
            raise ValueError(f"Invalid {key}")
    if len(metadata.get("compatibility", "")) > 500:
        raise ValueError("Compatibility exceeds 500 characters")
    extra = metadata.get("metadata", {})
    if not isinstance(extra, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in extra.items()):
        raise ValueError("Metadata must map strings to strings")

if __name__ == "__main__":
    validate_skill()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ASSETS / "progress.template.json"
    validate_progress(json.loads(path.read_text(encoding="utf-8")))
    print("Validation passed:", path.name)

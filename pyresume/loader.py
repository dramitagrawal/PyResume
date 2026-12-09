"""Load / save resume from YAML or JSON."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Union

import yaml

from .models import Resume


def load_resume(path: Union[str, Path]) -> Resume:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Resume file not found: {path}")

    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        data = yaml.safe_load(text)
    elif path.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        # try YAML first
        try:
            data = yaml.safe_load(text)
        except Exception:
            data = json.loads(text)

    return Resume(**data)


def save_resume(resume: Resume, path: Union[str, Path]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = resume.model_dump()

    if path.suffix.lower() == ".json":
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    else:
        path.write_text(
            yaml.safe_dump(data, sort_keys=False, allow_unicode=True, default_flow_style=False),
            encoding="utf-8",
        )

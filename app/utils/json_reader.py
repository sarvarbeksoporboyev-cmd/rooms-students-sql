from __future__ import annotations

import json
from pathlib import Path
from typing import Any, List, Mapping


class JsonReadError(RuntimeError):
    pass


def read_json_array(path: str) -> List[Mapping[str, Any]]:
    p = Path(path)
    if not p.exists():
        raise JsonReadError(f"File not found: {path}")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        raise JsonReadError(f"Invalid JSON in {path}: {e}") from e

    if not isinstance(data, list):
        raise JsonReadError(f"Expected a JSON array at root in {path}")
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise JsonReadError(f"Expected array of objects; item #{i} is {type(item)}")
    return data  # type: ignore[return-value]

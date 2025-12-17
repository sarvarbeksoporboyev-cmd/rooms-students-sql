from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from app.exporters.base import Exporter


@dataclass(frozen=True)
class JsonExporter(Exporter):
    indent: int = 2

    def export(self, payload: Any) -> str:
        return json.dumps(payload, ensure_ascii=False, indent=self.indent, default=str)

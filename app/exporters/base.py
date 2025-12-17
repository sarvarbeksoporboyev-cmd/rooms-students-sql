from __future__ import annotations

from typing import Any, Protocol


class Exporter(Protocol):
    def export(self, payload: Any) -> str: ...

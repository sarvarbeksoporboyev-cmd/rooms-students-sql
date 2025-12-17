from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Sequence
import xml.etree.ElementTree as ET

from app.exporters.base import Exporter


def _to_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def _append_mapping(parent: ET.Element, item_name: str, mapping: Mapping[str, Any]) -> None:
    item_el = ET.SubElement(parent, item_name)
    for k, v in mapping.items():
        child = ET.SubElement(item_el, k)
        child.text = _to_text(v)


@dataclass(frozen=True)
class XmlExporter(Exporter):
    root_name: str = "results"
    item_name: str = "item"

    def export(self, payload: Any) -> str:
        root = ET.Element(self.root_name)

        if isinstance(payload, Mapping):
            for section_name, section_value in payload.items():
                section_el = ET.SubElement(root, str(section_name))
                self._append_value(section_el, section_value)
        else:
            self._append_value(root, payload)

        # Pretty print (simple)
        self._indent(root)
        return ET.tostring(root, encoding="unicode")

    def _append_value(self, parent: ET.Element, value: Any) -> None:
        if isinstance(value, Mapping):
            _append_mapping(parent, self.item_name, value)
            return

        if isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
            for item in value:
                if isinstance(item, Mapping):
                    _append_mapping(parent, self.item_name, item)
                else:
                    child = ET.SubElement(parent, self.item_name)
                    child.text = _to_text(item)
            return

        parent.text = _to_text(value)

    def _indent(self, elem: ET.Element, level: int = 0) -> None:
        # Minimal pretty indentation
        i = "\n" + level * "  "
        if len(elem):
            if not elem.text or not elem.text.strip():
                elem.text = i + "  "
            for child in elem:
                self._indent(child, level + 1)
            if not elem.tail or not elem.tail.strip():
                elem.tail = i
        else:
            if level and (not elem.tail or not elem.tail.strip()):
                elem.tail = i

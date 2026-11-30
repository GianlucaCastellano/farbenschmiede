from typing import Any
from pydantic import BaseModel

try:
    from ..database import loadColors, saveColors
except ImportError:
    from database import loadColors, saveColors


class Color(BaseModel):
    code: str
    name: str
    hex: str


class ColorModel:
    @staticmethod
    def normalize_hex(hex_code: str) -> str:
        return "#" + hex_code.strip().lstrip("#").upper()

    @staticmethod
    def get_all(q: str | None = None) -> dict[str, Any]:
        if not q or not q.strip():
            return loadColors()

        term = q.strip().lower()
        hex_term = term.lstrip("#")
        return {
            key: data
            for key, data in loadColors().items()
            if term in key.lower()
            or term in data.get("name", "").lower()
            or hex_term in data.get("hex", "").lstrip("#").lower()
        }

    @staticmethod
    def get_one(color_id: str) -> dict[str, Any] | None:
        target = color_id.strip().lower()
        hex_target = ColorModel.normalize_hex(color_id)
        for key, data in loadColors().items():
            if key.lower() == target or data.get("hex", "").upper() == hex_target:
                return {"code": key, **data}
        return None

    @staticmethod
    def create(code: str, name: str, hex_code: str) -> dict[str, Any]:
        clean_code = code.strip()
        clean_name = name.strip()
        clean_hex = ColorModel.normalize_hex(hex_code)
        colors = loadColors()
        colors[clean_code] = {"name": clean_name, "hex": clean_hex}
        saveColors(colors)
        return {"code": clean_code, "name": clean_name, "hex": clean_hex}

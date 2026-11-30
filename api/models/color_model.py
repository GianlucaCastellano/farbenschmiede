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
    def is_valid_hex(hex_code: str) -> bool:
        clean = hex_code.strip().lstrip("#").upper()
        return len(clean) == 6 and all(c in "0123456789ABCDEF" for c in clean)

    @staticmethod
    def get_all() -> dict[str, Any]:
        return loadColors()

    @staticmethod
    def get_by_code(code: str) -> dict[str, Any] | None:
        target = code.strip().lower()
        for key, data in loadColors().items():
            if key.lower() == target:
                return {"code": key, **data}
        return None

    @staticmethod
    def get_by_hex(hex_code: str) -> dict[str, Any] | None:
        target = ColorModel.normalize_hex(hex_code)
        for key, data in loadColors().items():
            if data.get("hex", "").upper() == target:
                return {"code": key, **data}
        return None

    @staticmethod
    def search(q: str | None = None) -> dict[str, Any]:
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
    def create(code: str, name: str, hex_code: str) -> dict[str, Any]:
        clean_code = code.strip()
        clean_name = name.strip()
        clean_hex = ColorModel.normalize_hex(hex_code)
        colors = loadColors()
        colors[clean_code] = {"name": clean_name, "hex": clean_hex}
        saveColors(colors)
        return {"code": clean_code, "name": clean_name, "hex": clean_hex}

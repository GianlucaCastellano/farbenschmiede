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
    def search(
        q: str | None = None,
        name: str | None = None,
        code: str | None = None,
        hex_code: str | None = None,
    ) -> dict[str, Any]:
        q_val = q.strip().lower() if q else None
        name_val = name.strip().lower() if name else None
        code_val = code.strip().lower() if code else None
        hex_val = hex_code.strip().lstrip("#").upper() if hex_code else None

        results: dict[str, Any] = {}
        for key, data in loadColors().items():
            c_name = data.get("name", "")
            c_hex = data.get("hex", "")
            if q_val and q_val not in key.lower() and q_val not in c_name.lower() and q_val.lstrip("#") not in c_hex.lstrip("#").lower():
                continue
            if name_val and name_val not in c_name.lower():
                continue
            if code_val and code_val not in key.lower():
                continue
            if hex_val and hex_val not in c_hex.lstrip("#").upper():
                continue
            results[key] = data
        return results

    @staticmethod
    def create(code: str, name: str, hex_code: str) -> dict[str, Any]:
        clean_code = code.strip()
        clean_name = name.strip()
        clean_hex = ColorModel.normalize_hex(hex_code)
        colors = loadColors()
        colors[clean_code] = {"name": clean_name, "hex": clean_hex}
        saveColors(colors)
        return {"code": clean_code, "name": clean_name, "hex": clean_hex}

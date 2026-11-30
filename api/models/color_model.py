from typing import Any
from pydantic import BaseModel

try:
    from ..database import loadColors, saveColors
except ImportError:
    from database import loadColors, saveColors


class ColorCreate(BaseModel):
    code: str
    name: str
    hex: str


class ColorOut(BaseModel):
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
        clean_code = code.strip().lower()
        colors = loadColors()
        for key, data in colors.items():
            if key.lower() == clean_code:
                return {"code": key, **data}
        return None

    @staticmethod
    def get_by_hex(hex_code: str) -> dict[str, Any] | None:
        clean_hex = ColorModel.normalize_hex(hex_code)
        colors = loadColors()
        for code, data in colors.items():
            if data.get("hex", "").upper() == clean_hex:
                return {"code": code, **data}
        return None

    @staticmethod
    def search(
        q: str | None = None,
        name: str | None = None,
        code: str | None = None,
        hex_code: str | None = None,
    ) -> dict[str, Any]:
        colors = loadColors()
        q_clean = q.strip().lower() if q else None
        name_clean = name.strip().lower() if name else None
        code_clean = code.strip().lower() if code else None
        hex_clean = hex_code.strip().lstrip("#").upper() if hex_code else None

        results: dict[str, Any] = {}
        for key, data in colors.items():
            color_name = data.get("name", "")
            color_hex = data.get("hex", "")

            if q_clean and not (
                q_clean in key.lower()
                or q_clean in color_name.lower()
                or q_clean.lstrip("#") in color_hex.lstrip("#").lower()
            ):
                continue
            if name_clean and name_clean not in color_name.lower():
                continue
            if code_clean and code_clean not in key.lower():
                continue
            if hex_clean and hex_clean not in color_hex.lstrip("#").upper():
                continue

            results[key] = data

        return results

    @staticmethod
    def create(code: str, name: str, hex_code: str) -> dict[str, Any]:
        clean_code = code.strip()
        clean_name = name.strip()
        clean_hex = ColorModel.normalize_hex(hex_code)

        colors = loadColors()
        colors[clean_code] = {
            "name": clean_name,
            "hex": clean_hex,
        }
        saveColors(colors)
        return {"code": clean_code, "name": clean_name, "hex": clean_hex}

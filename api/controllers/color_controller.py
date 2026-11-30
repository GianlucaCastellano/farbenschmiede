from typing import Any
from fastapi import HTTPException

try:
    from ..models.color_model import ColorCreate, ColorModel
except ImportError:
    from models.color_model import ColorCreate, ColorModel


class ColorController:
    @staticmethod
    def get_status() -> dict[str, str]:
        return {"status": "API up and running on port 8000"}

    @staticmethod
    def get_all_colors() -> dict[str, Any]:
        return {"colors": ColorModel.get_all()}

    @staticmethod
    def search_colors(
        q: str | None = None,
        name: str | None = None,
        code: str | None = None,
        hex_code: str | None = None,
    ) -> dict[str, Any]:
        results = ColorModel.search(q=q, name=name, code=code, hex_code=hex_code)
        return {"count": len(results), "colors": results}

    @staticmethod
    def get_color_by_hex(hex_code: str) -> dict[str, Any]:
        color = ColorModel.get_by_hex(hex_code)
        if color is None:
            raise HTTPException(status_code=404, detail="Farbe mit diesem Hex-Code nicht gefunden")
        return color

    @staticmethod
    def get_single_color(color_id: str) -> dict[str, Any]:
        color = ColorModel.get_by_code(color_id) or ColorModel.get_by_hex(color_id)
        if color is None:
            raise HTTPException(status_code=404, detail="Farbe nicht gefunden")
        return color

    @staticmethod
    def create_color(item: ColorCreate) -> dict[str, Any]:
        clean_code = item.code.strip()
        clean_name = item.name.strip()

        if not clean_code or not clean_name:
            raise HTTPException(status_code=400, detail="Code und Name dürfen nicht leer sein")

        if not ColorModel.is_valid_hex(item.hex):
            raise HTTPException(status_code=400, detail="Ungültiger Hex-Code (erwartet z. B. #D6C794)")

        if ColorModel.get_by_code(clean_code) is not None:
            raise HTTPException(status_code=409, detail=f"Farbe '{clean_code}' existiert bereits")

        return ColorModel.create(clean_code, clean_name, item.hex)

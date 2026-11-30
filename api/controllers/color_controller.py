from typing import Any
from fastapi import HTTPException

try:
    from ..models.color_model import Color, ColorModel
except ImportError:
    from models.color_model import Color, ColorModel


class ColorController:
    @staticmethod
    def get_all() -> dict[str, Any]:
        return {"colors": ColorModel.get_all()}

    @staticmethod
    def search(
        q: str | None = None,
        name: str | None = None,
        code: str | None = None,
        hex_code: str | None = None,
    ) -> dict[str, Any]:
        results = ColorModel.search(q=q, name=name, code=code, hex_code=hex_code)
        return {"count": len(results), "colors": results}

    @staticmethod
    def get_one(color_id: str) -> dict[str, Any]:
        color = ColorModel.get_by_code(color_id) or ColorModel.get_by_hex(color_id)
        if color is None:
            raise HTTPException(status_code=404, detail="Farbe nicht gefunden")
        return color

    @staticmethod
    def create(item: Color) -> dict[str, Any]:
        if not item.code.strip() or not item.name.strip():
            raise HTTPException(status_code=400, detail="Code und Name dürfen nicht leer sein")
        if not ColorModel.is_valid_hex(item.hex):
            raise HTTPException(status_code=400, detail="Ungültiger Hex-Code (erwartet z. B. #D6C794)")
        if ColorModel.get_by_code(item.code) is not None:
            raise HTTPException(status_code=409, detail=f"Farbe '{item.code.strip()}' existiert bereits")
        return ColorModel.create(item.code, item.name, item.hex)

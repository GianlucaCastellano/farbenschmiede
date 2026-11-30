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
    def search(q: str | None = None) -> dict[str, Any]:
        results = ColorModel.search(q)
        return {"count": len(results), "colors": results}

    @staticmethod
    def get_one(color_id: str) -> dict[str, Any]:
        color = ColorModel.get_by_code(color_id) or ColorModel.get_by_hex(color_id)
        if color is None:
            raise HTTPException(status_code=404, detail="Farbe nicht gefunden")
        return color

    @staticmethod
    def create(item: Color) -> dict[str, Any]:
        return ColorModel.create(item.code, item.name, item.hex)

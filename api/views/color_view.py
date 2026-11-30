from fastapi import APIRouter, Query

try:
    from ..controllers.color_controller import ColorController
    from ..models.color_model import ColorCreate, ColorOut
except ImportError:
    from controllers.color_controller import ColorController
    from models.color_model import ColorCreate, ColorOut

router = APIRouter()


@router.get("/")
async def check_status():
    return ColorController.get_status()


@router.get("/colors")
async def read_colors():
    return ColorController.get_all_colors()


@router.get("/colors/search")
async def search_colors(
    q: str | None = Query(default=None, description="Freitextsuche über Code, Name und Hex"),
    name: str | None = Query(default=None, description="Filter nach Farbname"),
    code: str | None = Query(default=None, description="Filter nach Farbcode (z. B. RAL 10)"),
    hex: str | None = Query(default=None, description="Filter nach Hex-Code (mit oder ohne #)"),
):
    return ColorController.search_colors(q=q, name=name, code=code, hex_code=hex)


@router.get("/colors/hex/{hex_code}", response_model=ColorOut)
async def read_color_by_hex(hex_code: str):
    return ColorController.get_color_by_hex(hex_code)


@router.get("/colors/{color_id}", response_model=ColorOut)
async def read_single_color(color_id: str):
    return ColorController.get_single_color(color_id)


@router.post("/colors", status_code=201, response_model=ColorOut)
async def create_color(item: ColorCreate):
    return ColorController.create_color(item)

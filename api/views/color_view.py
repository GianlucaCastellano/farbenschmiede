from fastapi import APIRouter

try:
    from ..controllers.color_controller import ColorController
    from ..models.color_model import Color
except ImportError:
    from controllers.color_controller import ColorController
    from models.color_model import Color

router = APIRouter()


@router.get("/")
async def status():
    return {"status": "ok"}


@router.get("/colors")
async def read_colors():
    return ColorController.get_all()


@router.get("/colors/search")
async def search_colors(q: str | None = None):
    return ColorController.search(q)


@router.get("/colors/{color_id}", response_model=Color)
async def read_color(color_id: str):
    return ColorController.get_one(color_id)


@router.post("/colors", status_code=201, response_model=Color)
async def create_color(item: Color):
    return ColorController.create(item)

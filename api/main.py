from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from .views.color_view import router as color_router
except ImportError:
    from views.color_view import router as color_router

app = FastAPI(title="Farbschmiede API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(color_router)

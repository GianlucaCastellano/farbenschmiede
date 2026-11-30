import json
from pathlib import Path
from typing import Any

FILE_PATH = Path(__file__).parent / "color.json"


def loadColors() -> dict[str, Any]:
    if not FILE_PATH.exists():
        return {}
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}


def saveColors(colors: dict[str, Any]) -> None:
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(colors, file, indent=4, ensure_ascii=False)

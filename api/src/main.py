from fastapi import FastAPI
from colors import color

app = FastAPI()

@app.get("/colors")
async def read_root():
    return {"colors": color}
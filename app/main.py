from fastapi import FastAPI
from app.routes.process import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def home():
    return {"message": "Audio Dubbing Running"}
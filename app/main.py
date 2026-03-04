from fastapi import FastAPI

from app.authentication.router import router as authentication_router
from app.files.router import router as files_router

app = FastAPI()


@app.get("/healthcheck")
def healthcheck():
    return {"status": "ok"}


app.include_router(authentication_router)
app.include_router(files_router)

from fastapi import FastAPI
from app.routes.pdf import router

app = FastAPI()
app.include_router(router)

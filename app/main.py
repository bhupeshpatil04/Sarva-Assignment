from fastapi import FastAPI
from .routers import forms
from .database import init_db
import os

app = FastAPI(title="KPA Form Data API")
app.include_router(forms.router)

@app.on_event("startup")
async def startup():
    await init_db()

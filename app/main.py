from fastapi import FastAPI, Request
from app.routers import auth, pages, profile, analytics, admin, news
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os
from app.db.database import engine, metadata
from app.db import models
from app.core.init_db import create_initial_admin
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session

metadata.create_all(engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # при старте создаю таблицу если её нет
    metadata.create_all(bind=engine)
    
    #сессия
    with Session(engine) as db: 
        create_initial_admin(db)
        
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(auth.router)
app.include_router(pages.router)
app.include_router(profile.router)
app.include_router(analytics.router)
app.include_router(admin.router)
app.include_router(news.router)

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
templates = Jinja2Templates(directory="app/templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.exception_handler(404)
async def custom_404_handler(request: Request, __):
    return templates.TemplateResponse("404.html", {
        "request": request
    }, status_code=404)

@app.exception_handler(401)
async def custom_404_handler(request: Request, __):
    return templates.TemplateResponse("401.html", {
        "request": request
    }, status_code=401)
    


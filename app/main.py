from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import (
    custom_http_exception_handler, 
)
from app.db.database import Base, engine, get_db
import app.models  
from app.routers import auth, users,event


Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.add_exception_handler(HTTPException, custom_http_exception_handler)

#  Thêm CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=settings.API_V1_STR)
app.include_router(users.router, prefix=settings.API_V1_STR)
app.include_router(event.router, prefix=settings.API_V1_STR)


@app.get("/health-check", tags=["Health Check"])
def health_check():
    return {"status": "ok"}
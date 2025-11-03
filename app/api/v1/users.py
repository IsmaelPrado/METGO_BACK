# app/routes/user_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.user_schema import UserProfile
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/me", response_model=UserProfile)
def read_users_me(current_user=Depends(get_current_user)):
    """
    Retorna la información del usuario autenticado
    """
    return current_user

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.auth.schemas import UserCreate, UserRead
from app.auth.service import register_user, EmailAlreadyExists

router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)

@router.post("/register", response_model=UserRead)
def register(data: UserCreate, db: Session = Depends(get_db)):
    try:
        return register_user(db, data)
    except EmailAlreadyExists:
        raise HTTPException(status_code=409, detail="Email already exists")








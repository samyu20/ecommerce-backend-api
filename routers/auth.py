from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from security import verify_password
from auth_handler import create_access_token
import crud
from database import get_db
from schemas import UserCreate, UserResponse
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/login")
def login(
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: Session = Depends(get_db)
):
    db_user = crud.get_user_by_username(
        db,
        form_data.username
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
            form_data.password,
            db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "sub": str(db_user.id),
            "role": db_user.role
        }
    )

    return {
        "access_token": token,
        "username": db_user.username,
        "token_type": "bearer"
    }


@router.post(
    "/register",
    response_model=UserResponse
)
def register_user(
        user: UserCreate,
        db: Session = Depends(get_db)
):
    if crud.get_user_by_username(
            db,
            user.username
    ):
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    if crud.get_user_by_email(
            db,
            user.email
    ):
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    return crud.create_user(
        db,
        user
    )

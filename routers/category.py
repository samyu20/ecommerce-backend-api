from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
from database import get_db
from schemas import CategoryCreate
from dependencies import admin_required

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("")
def create_category(
        category: CategoryCreate,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.create_category(
        db,
        category
    )


@router.get("")
def get_categories(
        db: Session = Depends(get_db)
):
    return crud.get_categories(db)


@router.get("/{category_id}")
def get_category(
        category_id: int,
        db: Session = Depends(get_db)
):
    return crud.get_category_by_id(
        db,
        category_id
    )


@router.put("/{category_id}")
def update_category(
        category_id: int,
        category: CategoryCreate,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.update_category(
        db,
        category_id,
        category
    )


@router.delete("/{category_id}")
def delete_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.delete_category(
        db,
        category_id
    )

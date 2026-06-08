from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import get_current_user, admin_required

import crud
from database import get_db
from schemas import ProductCreate, ProductResponse

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("")
def create_product(
        product: ProductCreate,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.create_product(
        db,
        product
    )


@router.get(
    "",
    response_model=list[ProductResponse]
)
def get_products(
        db: Session = Depends(get_db)
):
    return crud.get_products(db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
        product_id: int,
        db: Session = Depends(get_db)
):
    return crud.get_product_by_id(
        db,
        product_id
    )


@router.put("/{product_id}")
def update_product(
        product_id: int,
        product: ProductCreate,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.update_product(
        db,
        product_id,
        product
    )


@router.delete("/{product_id}")
def delete_product(
        product_id: int,
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.delete_product(
        db,
        product_id
    )

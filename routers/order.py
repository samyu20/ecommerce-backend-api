from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
from database import get_db
from schemas import OrderCreate, OrderResponse
from dependencies import get_current_user, admin_required

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

@router.post("/", response_model=OrderResponse)
def place_order(
        order: OrderCreate,
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):
    user_id = int(current_user["sub"])

    result = crud.create_order(
        db,
        user_id,
        order.product_id,
        order.quantity
    )

    if result == "INSUFFICIENT_STOCK":
        raise HTTPException(
            status_code=400,
            detail="Not enough stock"
        )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return result

@router.get("/", response_model=list[OrderResponse])
def my_orders(
        db: Session = Depends(get_db),
        current_user=Depends(get_current_user)
):
    user_id = int(current_user["sub"])

    return crud.get_user_orders(
        db,
        user_id
    )

@router.get("/all")
def all_orders(
        db: Session = Depends(get_db),
        current_user=Depends(admin_required)
):
    return crud.get_all_orders(db)
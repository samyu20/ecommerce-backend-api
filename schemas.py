from pydantic import BaseModel, Field, EmailStr


class ProductCreate(BaseModel):
    name: str = Field(
        min_length=3,
        max_length=100
    )

    description: str = Field(
        min_length=5,
        max_length=255
    )

    price: float = Field(
        gt=0
    )

    stock: int = Field(ge=0)

    category_id: int


class CategoryCreate(BaseModel):
    name: str = Field(
        min_length=3,
        max_length=100
    )


class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    stock: int
    category: CategoryResponse

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    username: str = Field(
        min_length=3,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        min_length=6
    )


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str

class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

class OrderResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    total_price: float

    class Config:
        from_attributes = True

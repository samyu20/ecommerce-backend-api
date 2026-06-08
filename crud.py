from sqlalchemy.orm import Session

from models import Product, Category, User, Order
from schemas import ProductCreate, CategoryCreate
from schemas import UserCreate
from security import hash_password


def create_product(db: Session, product: ProductCreate):

    category = db.query(Category).filter(
        Category.id == product.category_id
    ).first()

    if not category:
        return None

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()


def update_product(
        db: Session,
        product_id: int,
        updated_product: ProductCreate
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product:
        product.name = updated_product.name
        product.description = updated_product.description
        product.price = updated_product.price
        product.stock = updated_product.stock
        product.category_id = updated_product.category_id

        db.commit()
        db.refresh(product)

    return product


def delete_product(db: Session, product_id: int):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product:
        db.delete(product)
        db.commit()

    return product


def create_category(db, category: CategoryCreate):
    new_category = Category(
        name=category.name
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


def get_categories(db):
    return db.query(Category).all()


def get_category_by_id(db, category_id: int):
    return db.query(Category).filter(
        Category.id == category_id
    ).first()


def update_category(
        db,
        category_id: int,
        category: CategoryCreate
):
    existing_category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if existing_category:
        existing_category.name = category.name

        db.commit()
        db.refresh(existing_category)

    return existing_category


def delete_category(
        db,
        category_id: int
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category:
        db.delete(category)
        db.commit()

    return category


def get_products(db: Session):
    return db.query(Product).all()


def get_user_by_username(
        db: Session,
        username: str
):
    return db.query(User).filter(
        User.username == username
    ).first()


def get_user_by_email(
        db: Session,
        email: str
):
    return db.query(User).filter(
        User.email == email
    ).first()


def create_user(
        db: Session,
        user: UserCreate
):
    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(
            user.password
        ),
        role="customer"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def create_order(db: Session, user_id: int, product_id: int, quantity: int):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        return None

    if product.stock < quantity:
        return "INSUFFICIENT_STOCK"

    total_price = product.price * quantity

    new_order = Order(
        user_id=user_id,
        product_id=product_id,
        quantity=quantity,
        total_price=total_price
    )

    product.stock -= quantity

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

def get_user_orders(db: Session, user_id: int):
    return db.query(Order).filter(
        Order.user_id == user_id
    ).all()

def get_all_orders(db: Session):
    return db.query(Order).all()



















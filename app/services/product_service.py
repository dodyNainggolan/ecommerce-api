from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.models import Product
from app.schemas.schemas import ProductCreate

def get_all_products(db: Session) -> list[Product]:
    return db.query(Product).all()

def get_product_by_id(db: Session, product_id: str) -> Product:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

def create_product(db: Session, product_in: ProductCreate) -> Product:
    existing = db.query(Product).filter(Product.sku == product_in.sku).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="SKU already registered")

    new_product = Product(**product_in.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def update_product(db: Session, product_id: str, updated_data: ProductCreate) -> Product:
    product = get_product_by_id(db, product_id)

    if updated_data.sku != product.sku:
        sku_check = db.query(Product).filter(Product.sku == updated_data.sku).first()
        if sku_check:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="SKU already registered by another product",
            )

    for key, value in updated_data.model_dump().items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: str) -> None:
    product = get_product_by_id(db, product_id)
    db.delete(product)
    db.commit()
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.product import Product
from app.schemas.product import ProductRequestDTO, ProductUpdateDTO


def create_product(db: Session, product: ProductRequestDTO):
    try:
        new_product = Product(
            name=product.name,
            price=product.price,
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return new_product

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, thêm sản phẩm thất bại"
        )


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()


def update_product(db: Session, product_id: int, product: ProductUpdateDTO):
    product_update = db.query(Product).filter(Product.id == product_id).first()

    if not product_update:
        return None

    try:
        product_update.name = product.name
        product_update.price = product.price

        db.commit()
        db.refresh(product_update)

        return product_update

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, cập nhật sản phẩm thất bại"
        )


def delete_product(db: Session, product_id: int):
    product_del = db.query(Product).filter(Product.id == product_id).first()

    if not product_del:
        return None

    try:
        # Chốt lại dữ liệu trước khi xóa, vì sau khi commit
        # SQLAlchemy sẽ expire object -> không thể đọc lại thuộc tính được nữa
        deleted_data = {
            "id": product_del.id,
            "name": product_del.name,
            "price": product_del.price,
        }

        db.delete(product_del)
        db.commit()

        return deleted_data

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, xóa sản phẩm thất bại"
        )

from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.product import ProductRequestDTO, ProductUpdateDTO
from app.services.product import (
    create_product,
    get_all_products,
    get_product,
    update_product,
    delete_product,
)

router = APIRouter(prefix="/products", tags=["Products"])


def build_response(status_code: int, message: str, data=None, error=None):
    """Chuẩn hóa cấu trúc response trả về cho toàn bộ API."""
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("")
def get_products(db: Session = Depends(get_db)):
    products = get_all_products(db)

    return build_response(
        status.HTTP_200_OK, "Lấy danh sách sản phẩm thành công", data=products
    )


@router.get("/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    db_product = get_product(db, product_id)

    if not db_product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm!")

    return build_response(
        status.HTTP_200_OK, "Lấy chi tiết sản phẩm thành công", data=db_product
    )


@router.post("", status_code=status.HTTP_201_CREATED)
def add_product(product: ProductRequestDTO, db: Session = Depends(get_db)):
    db_product = create_product(db, product)

    return build_response(
        status.HTTP_201_CREATED, "Thêm sản phẩm thành công", data=db_product
    )


@router.put("/{product_id}")
def update_product_by_id(
    product_id: int, product: ProductUpdateDTO, db: Session = Depends(get_db)
):
    db_product = update_product(db, product_id, product)

    if not db_product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm để cập nhật!")

    return build_response(
        status.HTTP_200_OK, "Cập nhật sản phẩm thành công", data=db_product
    )


@router.delete("/{product_id}")
def delete_product_by_id(product_id: int, db: Session = Depends(get_db)):
    deleted_data = delete_product(db, product_id)

    if not deleted_data:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm để xóa!")

    return build_response(
        status.HTTP_200_OK, "Xóa sản phẩm thành công", data=deleted_data
    )

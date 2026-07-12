from pydantic import BaseModel, Field


class ProductRequestDTO(BaseModel):
    """Dùng khi thêm sản phẩm mới."""
    name: str = Field(min_length=1)
    price: float = Field(gt=0)


class ProductUpdateDTO(BaseModel):
    """Dùng khi cập nhật sản phẩm (cập nhật name và price)."""
    name: str = Field(min_length=1)
    price: float = Field(gt=0)


class ProductResponseDTO(BaseModel):
    """Dùng để trả dữ liệu sản phẩm ra client."""
    id: int
    name: str
    price: float

    class Config:
        from_attributes = True

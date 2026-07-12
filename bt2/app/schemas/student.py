from pydantic import BaseModel, EmailStr, Field


class StudentRequestDTO(BaseModel):
    """Dùng khi thêm sinh viên mới."""
    full_name: str = Field(min_length=1)
    email: EmailStr
    major: str = Field(min_length=1)
    gpa: float = Field(ge=0, le=4)


class StudentUpdateDTO(BaseModel):
    """Dùng khi cập nhật thông tin sinh viên."""
    full_name: str = Field(min_length=1)
    email: EmailStr
    major: str = Field(min_length=1)
    gpa: float = Field(ge=0, le=4)


class StudentResponseDTO(BaseModel):
    """Dùng để trả dữ liệu sinh viên ra client."""
    id: int
    full_name: str
    email: EmailStr
    major: str
    gpa: float

    class Config:
        from_attributes = True

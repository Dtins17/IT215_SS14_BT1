from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.student import StudentRequestDTO, StudentUpdateDTO
from app.services.student import (
    create_student,
    get_all_students,
    get_student,
    update_student,
    delete_student,
)

router = APIRouter(prefix="/students", tags=["Students"])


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
def get_students(db: Session = Depends(get_db)):
    students = get_all_students(db)

    return build_response(
        status.HTTP_200_OK, "Lấy danh sách sinh viên thành công", data=students
    )


@router.get("/{student_id}")
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    db_student = get_student(db, student_id)

    if not db_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên!")

    return build_response(
        status.HTTP_200_OK, "Lấy chi tiết sinh viên thành công", data=db_student
    )


@router.post("", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentRequestDTO, db: Session = Depends(get_db)):
    db_student = create_student(db, student)

    return build_response(
        status.HTTP_201_CREATED, "Thêm sinh viên thành công", data=db_student
    )


@router.put("/{student_id}")
def update_student_by_id(
    student_id: int, student: StudentUpdateDTO, db: Session = Depends(get_db)
):
    db_student = update_student(db, student_id, student)

    if not db_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên để cập nhật!")

    return build_response(
        status.HTTP_200_OK, "Cập nhật sinh viên thành công", data=db_student
    )


@router.delete("/{student_id}")
def delete_student_by_id(student_id: int, db: Session = Depends(get_db)):
    deleted_data = delete_student(db, student_id)

    if not deleted_data:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên để xóa!")

    return build_response(
        status.HTTP_200_OK, "Xóa sinh viên thành công", data=deleted_data
    )

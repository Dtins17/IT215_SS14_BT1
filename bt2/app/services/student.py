from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.student import Student
from app.schemas.student import StudentRequestDTO, StudentUpdateDTO


def create_student(db: Session, student: StudentRequestDTO):
    try:
        new_student = Student(
            full_name=student.full_name,
            email=student.email,
            major=student.major,
            gpa=student.gpa,
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email sinh viên đã tồn tại")

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, thêm sinh viên thất bại"
        )


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()


def update_student(db: Session, student_id: int, student: StudentUpdateDTO):
    student_update = db.query(Student).filter(Student.id == student_id).first()

    if not student_update:
        return None

    try:
        student_update.full_name = student.full_name
        student_update.email = student.email
        student_update.major = student.major
        student_update.gpa = student.gpa

        db.commit()
        db.refresh(student_update)

        return student_update

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email sinh viên đã tồn tại")

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, cập nhật sinh viên thất bại"
        )


def delete_student(db: Session, student_id: int):
    student_del = db.query(Student).filter(Student.id == student_id).first()

    if not student_del:
        return None

    try:
        # Chốt lại dữ liệu trước khi xóa, vì sau khi commit
        # SQLAlchemy sẽ expire object -> không thể đọc lại thuộc tính được nữa
        deleted_data = {
            "id": student_del.id,
            "full_name": student_del.full_name,
            "email": student_del.email,
            "major": student_del.major,
            "gpa": student_del.gpa,
        }

        db.delete(student_del)
        db.commit()

        return deleted_data

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Đã xảy ra lỗi hệ thống, xóa sinh viên thất bại"
        )

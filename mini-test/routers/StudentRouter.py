from fastapi import APIRouter, status, Depends, Request
from typing import Annotated
from sqlalchemy.orm import Session

from core import get_db
from schemas import StudentDetailResponse, StudentCreate
from common import success_response, StandardResponse, error_response
from services import read_all_student, create_student

router = APIRouter(prefix="/students", tags=["students"])
db_dependency = Annotated[Session, Depends(get_db)]
 

@router.get(
    "",
    response_model=StandardResponse[list[StudentDetailResponse]],
    status_code=status.HTTP_200_OK,
)
def read_all_student_endpoint(db: db_dependency, request: Request):
    student_list = read_all_student(db)
    return success_response(
        request=request,
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách sinh viên thành công!",
        data=[StudentDetailResponse.model_validate(s) for s in student_list],
    )


@router.post(
    "",
    response_model=StandardResponse[StudentDetailResponse],
    status_code=status.HTTP_201_CREATED,
)
def create_student_endpoint(
    db: db_dependency, request: Request, student_in: StudentCreate
):
    result = create_student(db, student_in, student_in.class_id)

    if result is None:
        return error_response(
            request=request,
            status_code=status.HTTP_404_NOT_FOUND,
            message="Không tìm thấy lớp học!",
            error="ERR-CLASS-01",
        )

    if isinstance(result, str):
        return error_response(
            request=request,
            status_code=status.HTTP_400_BAD_REQUEST,
            message="Mã sinh viên đã tồn tại!",
            error="ERR-STUDENT-01",
        )

    return success_response(
        request=request,
        status_code=status.HTTP_201_CREATED,
        message="Thêm mới sinh viên thành công!",
        data=StudentDetailResponse.model_validate(result),
    )

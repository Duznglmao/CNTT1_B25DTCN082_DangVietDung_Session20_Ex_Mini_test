from pydantic import BaseModel, EmailStr, Field, ConfigDict


class StudentBase(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr = Field(...)
    class_id: int = Field(..., ge=1)


class StudentCreate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

 
class StudentDetailResponse(StudentResponse):
    classroom: "ClassroomResponse"
    model_config = ConfigDict(from_attributes=True)

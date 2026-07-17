from sqlalchemy.orm import Session, joinedload
from models import StudentModel, ClassroomModel
from schemas import StudentCreate


def read_all_student(db: Session):
    return db.query(StudentModel).options(joinedload(StudentModel.classroom)).all()


def create_student(db: Session, student_in: StudentCreate, class_id: int):
    classroom = db.get(ClassroomModel, class_id)
    if not classroom:
        return None
 
    check_student_code = (
        db.query(StudentModel)
        .filter(StudentModel.student_code == student_in.student_code)
        .first()
    )
    if check_student_code:
        return "bị trùng"

    new_student = StudentModel(**student_in.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

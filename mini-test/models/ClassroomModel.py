from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core import Base


class ClassroomModel(Base):
    __tablename__ = "classrooms"

    id: Mapped[int] = mapped_column(primary_key=True)
    class_code: Mapped[str] = mapped_column(String(10))
    class_name: Mapped[str] = mapped_column(String(100))

    students: Mapped[list["StudentModel"]] = relationship(
        "StudentModel", back_populates="classroom"
    )
 
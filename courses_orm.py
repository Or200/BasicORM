from typing import Optional
from sqlmodel import SQLModel, Field, create_engine, Session, select

engine = create_engine("sqlite:///courses.db", echo = True)

class Course(SQLModel, table=True):
    id: Optional[int] = Field(default = None, primary_key = True)
    name: str
    hours: int
    is_active: bool = True

def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)

def add_course(name: str, hours: int, is_active: bool = True) -> None:
    course = Course(name=name, hours=hours, is_active=is_active)
    with Session(engine) as session:
        session.add(course)
        session.commit()
        session.refresh(course)
        print(f"Added course with id={course.id}")

def get_active_courses() -> list[Course]:
    with Session(engine) as session:
        statement = select(Course).where(Course.is_active == True)
        results = session.exec(statement)
        courses = results.all()
        return courses

def get_by_id(find_id):
    with Session(engine) as session:
        statement = select(Course).where(Course.id == find_id)
        results = session.exec(statement)
        return results.all()
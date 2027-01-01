import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, Session

# путь к папке, где лежит .env файл
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "postgres")

DB_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DB_URL)

Base = declarative_base()


class Student(Base):
    """Таблица student."""
    __tablename__ = "student"

    user_id = Column(Integer, primary_key=True)
    level = Column(String)
    education_form = Column(String)
    subject_id = Column(Integer)


class StudentTable:
    """Работа с таблицей student напрямую (это объект db)."""

    def create(self, user_id, level, education_form, subject_id):
        with Session(engine, expire_on_commit=False) as s:
            student = Student(user_id=user_id,
                              level=level,
                              education_form=education_form,
                              subject_id=subject_id)
            s.add(student)
            s.commit()
            return student.user_id

    def update(self, user_id, new_level, new_education_form, new_subject_id):
        with Session(engine) as s:
            student = s.get(Student, user_id)
            assert student is not None, f"Студент user_id={user_id} не найден"
            student.level = new_level
            student.education_form = new_education_form
            student.subject_id = new_subject_id
            s.commit()

    def delete(self, user_id):
        with Session(engine) as s:
            student = s.get(Student, user_id)
            if student:
                s.delete(student)
                s.commit()

    def get_students(self):
        with Session(engine) as s:
            return s.query(Student).all()

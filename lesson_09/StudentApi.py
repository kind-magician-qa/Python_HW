from sqlalchemy import func
from sqlalchemy.orm import Session

from StudentTable import StudentTable, Student, engine


class StudentApi:
    """Операции со студентами через слой таблицы (это объект api)."""

    def __init__(self):
        self.table = StudentTable()

    def create_student(self, user_id, level, education_form, subject_id):
        return self.table.create(user_id, level, education_form, subject_id)

    def edit_student(self, user_id, new_level, new_education_form, new_subject_id):
        self.table.update(user_id, new_level, new_education_form, new_subject_id)

    def remove_student(self, user_id):
        self.table.delete(user_id)

    def get_student_list(self):
        return self.table.get_students()

    def get_max_student_id(self):
        with Session(engine) as s:
            return s.query(func.max(Student.user_id)).scalar()

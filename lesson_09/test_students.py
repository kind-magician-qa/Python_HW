# import pytest
#
# from StudentApi import StudentApi
# from StudentTable import StudentTable


def find_student(students, user_id):
    for student in students:
        if student.user_id == user_id:
            return student
    return None


def get_free_id(api):
    """Возвращает свободный user_id: максимальный + 1 (или 1 для пустой таблицы)."""
    max_id = api.get_max_student_id()
    return (max_id or 0) + 1


def test_create_student(api, db, student_ids):
    # шаг 1 — создать студента через api
    user_id = get_free_id(api)
    student_ids.append(user_id)  # регистрируем на уборку сразу после выбора id
    api.create_student(user_id, "Beginner", "очная", 101)

    # шаг 2 — получить список из БД
    db_students = db.get_students()

    # шаг 3 — сверить все поля
    created = find_student(db_students, user_id)
    assert created is not None, "Созданный студент не появился в БД"
    assert created.level == "Beginner", "level в БД не совпадает с отправленным через API"
    assert created.education_form == "очная", "education_form в БД не совпадает с отправленным через API"
    assert created.subject_id == 101, "subject_id в БД не совпадает с отправленным через API"

    # уборка не нужна: фикстура student_ids удалит студента даже при падении теста


def test_update_student(api, db, student_ids):
    # подготовка — создаём студента
    user_id = get_free_id(api)
    student_ids.append(user_id)
    db.create(user_id, "1", "очная", 101)

    # шаг 1 — изменить через api: все три поля
    api.edit_student(user_id, "2", "заочная", 102)

    # шаг 2 — получить списки из БД и через api
    db_students = db.get_students()

    # шаг 3 — сверить
    updated = find_student(db_students, user_id)
    assert updated is not None, "Студент пропал из БД после изменения"
    assert updated.level == "2", "level в БД не совпадает с изменённым через API"
    assert updated.education_form == "заочная", "education_form в БД не совпадает с изменённым через API"
    assert updated.subject_id == 102, "subject_id в БД не совпадает с изменённым через API"

    # сверка слоёв: чтение по api даёт те же значения, что БД
    api_student = find_student(api.get_student_list(), user_id)
    assert api_student.level == updated.level
    assert api_student.education_form == updated.education_form
    assert api_student.subject_id == updated.subject_id


def test_delete_student(api, db, student_ids):
    # подготовка — создаём студента-жертву
    user_id = get_free_id(api)
    student_ids.append(user_id)
    db.create(user_id, "1", "очная", 101)

    # шаг 1 — удалить через api
    api.remove_student(user_id)

    # шаг 2 — получить списки из БД и через api
    db_students = db.get_students()
    api_students = api.get_student_list()

    # шаг 3 — сверить: студента нет ни в БД, ни в списке api
    assert find_student(db_students, user_id) is None, "БД находит удалённого студента"
    assert find_student(api_students, user_id) is None, "API находит удалённого студента"

    # уборка не нужна: db.delete() в фикстуре безопасен для уже удалённого студента

import pytest

from StudentApi import StudentApi
from StudentTable import StudentTable


@pytest.fixture
def api():
    """Слой API (объект api)."""
    return StudentApi()


@pytest.fixture
def db():
    """Прямой доступ к таблице (объект db)."""
    return StudentTable()


@pytest.fixture
def student_ids(db):
    """Гарантированная уборка тестовых данных.

    Тест добавляет сюда user_id сразу после создания студента.
    Код после yield выполняется всегда — даже если тест упал
    с ошибкой или ассертом. db.delete() безопасен для
    уже удалённых студентов (внутри проверка if student).
    """
    created = []
    yield created
    for user_id in created:
        db.delete(user_id)
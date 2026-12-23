import os
import sys
import uuid
from pathlib import Path

import pytest
from dotenv import load_dotenv

# Сначала все импорты, потом исполняемый код
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pages.api import ProjectAPI  # noqa: E402

load_dotenv(Path(__file__).resolve().parent / ".env")

API_KEY = os.getenv("YOUGILE_API_KEY", "")


@pytest.fixture
def api():
    """Клиент Yougile с авторизацией. Если ключ не задан — тесты пропустятся."""
    if not API_KEY:
        pytest.skip("Не задан API-ключ. Установите переменную окружения YOUGILE_API_KEY")
    return ProjectAPI(api_key=API_KEY)


@pytest.fixture
def project_id(api):
    """Создаёт тестовый проект и удаляет его после теста."""
    payload = {"title": f"Autotest project {uuid.uuid4()}"}
    resp = api.create_project(payload)
    assert resp.status_code == 201, f"Не удалось создать проект: {resp.text}"
    pid = resp.json()["id"]

    yield pid

    # Уборка после теста
    api.delete_project(pid)

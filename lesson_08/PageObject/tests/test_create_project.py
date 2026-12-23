import uuid

import pytest


def test_create_project_positive(api):
    """Позитивный тест: валидный запрос создаёт проект (201) и его можно получить по id."""
    payload = {"title": f"Проект из автотеста {uuid.uuid4()}"}

    resp = api.create_project(payload)

    assert resp.status_code == 201, f"Ожидался 201, получен {resp.status_code}: {resp.text}"
    body = resp.json()
    assert "id" in body, f"В ответе нет id проекта: {body}"

    # проверяем, что проект реально создался
    got = api.get_project(body["id"])
    assert got.status_code == 200, f"Проект не найден после создания: {got.text}"
    assert got.json()["title"] == payload["title"]


@pytest.mark.parametrize("payload, expected_status", [
    ({"title": ""}, 400),        # пустой title
    ({}, 400),                   # title отсутствует вообще
])
def test_create_project_negative(api, payload, expected_status):
    """Негативные тесты: невалидные данные не должны создавать проект."""
    resp = api.create_project(payload)

    assert resp.status_code == expected_status, \
        f"Ожидался {expected_status}, получен {resp.status_code}: {resp.text}"

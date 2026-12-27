import uuid

import pytest


def test_create_project_positive(api):
  """Позитивный тест: валидный запрос создаёт проект (201) и его можно получить по id."""
  payload = {"title": f"Проект из автотеста {uuid.uuid4()}"}

  resp = api.create_project(payload)

  assert resp.status_code == 201, f"Ожидался 201, получен {resp.status_code}: {resp.text}"
  body = resp.json()
  assert "id" in body, f"В ответе нет id проекта: {body}"
  project_id = body["id"]

  try:
      # проверяем, что проект реально создался
      got = api.get_project(project_id)
      assert got.status_code == 200, f"Проект не найден после создания: {got.text}"
      assert got.json()["title"] == payload["title"], \
          f"Заголовок не совпадает: ожидали {payload['title']!r}, получили {got.json().get('title')!r}"
  finally:
      # Удаление созданного проекта, даже если ассерты выше упали
      del_resp = api.delete_project(project_id)
      assert del_resp.status_code in (200, 204), \
          f"Не удалось удалить проект {project_id}: {del_resp.status_code}: {del_resp.text}"


@pytest.mark.parametrize("payload, expected_status, expected_message", [
  ({"title": ""}, 400, "title"),   # пустой title
  ({}, 400, "title"),              # title отсутствует вообще
])
def test_create_project_negative(api, payload, expected_status, expected_message):
  """Негативные тесты: невалидные данные не должны создавать проект."""
  resp = api.create_project(payload)

  assert resp.status_code == expected_status, \
      f"Ожидался {expected_status}, получен {resp.status_code}: {resp.text}"

  body = resp.json()
  assert "message" in body, \
      f"В ответе нет поля message с ошибкой: {body}"
  assert expected_message in str(body["message"]).lower(), \
      f"В сообщении об ошибке нет упоминания {expected_message!r}: {body['message']}"

import uuid


def test_get_project_positive(api, project_id):
    """Позитивный тест: существующий проект возвращается с корректными полями."""
    resp = api.get_project(project_id)

    assert resp.status_code == 200, f"Ожидался 200, получен {resp.status_code}: {resp.text}"

    project = resp.json()
    assert project["id"] == project_id
    assert "title" in project, f"В проекте нет поля title: {project}"


def test_get_project_negative(api):
  """Негативный тест: запрос несуществующего проекта возвращает 404 с сообщением об ошибке."""
  fake_id = str(uuid.uuid4())

  resp = api.get_project(fake_id)

  assert resp.status_code == 404, \
      f"Ожидался 404, получен {resp.status_code}: {resp.text}"

  body = resp.json()
  assert "message" in body, \
      f"В ответе нет поля message с ошибкой: {body}"
  assert body["message"] == "Проект не найден", \
      f"Неожиданное сообщение об ошибке: {body['message']!r}"

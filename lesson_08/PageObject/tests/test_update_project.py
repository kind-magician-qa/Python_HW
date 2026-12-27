import uuid


def test_update_project_positive(api, project_id):
    """Позитивный тест: изменение проекта обновляет его поля."""
    new_title = f"Обновлённое название {uuid.uuid4()}"

    resp = api.update_project(project_id, {"title": new_title})

    assert resp.status_code == 200, f"Ожидался 200, получен {resp.status_code}: {resp.text}"

    # проверяем, что изменения применились
    got = api.get_project(project_id)
    assert got.status_code == 200
    assert got.json()["title"] == new_title


def test_update_project_negative(api):
    """Негативный тест: изменение несуществующего проекта возвращает 404."""
    fake_id = str(uuid.uuid4())

    resp = api.update_project(fake_id, {"title": "Такого проекта нет"})

    assert resp.status_code == 404, \
        f"Ожидался 404, получен {resp.status_code}: {resp.text}"

    body = resp.json()
    print(resp.text)
    assert "message" in body, \
        f"В ответе нет поля message с ошибкой: {body}"
    print(resp.text)
    assert body["message"] == "Проект не найден", \
        f"Неожиданное сообщение об ошибке: {body['message']!r}"

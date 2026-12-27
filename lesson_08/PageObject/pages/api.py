import requests

BASE_URL = "https://ru.yougile.com/api-v2"


class ProjectAPI:
    """Обёртка над методами Yougile /api-v2/projects (паттерн PageObject).

    Все тесты работают не с requests напрямую, а через этот класс:
    если меняется API — правим только здесь, а не в каждом тесте.
    """

    def __init__(self, api_key, base_url=BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        })

    # [POST] /api-v2/projects — создание проекта
    def create_project(self, payload):
        return self.session.post(f"{self.base_url}/projects", json=payload)

    # [PUT] /api-v2/projects/{id} — изменение проекта
    def update_project(self, project_id, payload):
        return self.session.put(f"{self.base_url}/projects/{project_id}", json=payload)

    # [GET] /api-v2/projects/{id} — получение проекта
    def get_project(self, project_id):
        return self.session.get(f"{self.base_url}/projects/{project_id}")

    # [PUT] /api-v2/projects/{id} с {"deleted": true}
    # (в Yougile API v2 у проектов нет метода DELETE)
    def delete_project(self, project_id):
        return self.session.put(
            f"{self.base_url}/projects/{project_id}",
            json={"deleted": True},
        )

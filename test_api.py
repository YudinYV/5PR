from fastapi.testclient import TestClient
from api import app, STUDENT
from model import Todo

client = TestClient(app)


def test_crud_flow():
    # очищаем список
    r = client.delete("/todo")
    assert r.status_code == 200

    # добавить
    r = client.post("/todo", json={"id": 1, "item": "first"})
    assert r.status_code == 201
    msg = r.json().get("message", "")
    assert STUDENT['name'].split()[1].lower() in msg.lower() or STUDENT['name'].split()[0].lower() in msg.lower()

    # получить список
    r = client.get("/todo")
    assert r.status_code == 200
    data = r.json()
    assert "todos" in data and len(data["todos"]) == 1

    # получить одиночную
    r = client.get("/todo/1")
    assert r.status_code == 200
    assert r.json()["todo"]["id"] == 1

    # обновить
    r = client.put("/todo/1", json={"item": "updated"})
    assert r.status_code == 200

    # удалить
    r = client.delete("/todo/1")
    assert r.status_code == 200

    # проверить отсутствие
    r = client.get("/todo/1")
    assert r.status_code == 404

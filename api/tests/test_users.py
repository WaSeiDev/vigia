def test_create_user_valid(client, home):
    respuesta = client.post(
        "/users", json={"name": "Walther Seidel", "home_id": home.id}
    )
    assert respuesta.status_code == 201
    assert respuesta.json()["name"] == "Walther Seidel"
    assert respuesta.json()["home_id"] == home.id


def test_create_user_duplicated_telegram(client, home):
    respuesta1 = client.post(
        "/users",
        json={"name": "Walther Seidel", "home_id": home.id, "telegram_id": 123456},
    )
    respuesta2 = client.post(
        "/users",
        json={"name": "Carolina Fontal", "home_id": home.id, "telegram_id": 123456},
    )
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 409
    assert respuesta2.json() == {"detail": "ID de telegram ya fue registrado"}


def test_create_two_users_without_telegram(client, home):
    respuesta1 = client.post(
        "/users",
        json={"name": "Walther Seidel", "home_id": home.id},
    )
    respuesta2 = client.post(
        "/users",
        json={"name": "Carolina Fontal", "home_id": home.id},
    )
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 201


def test_create_user_with_invalid_home(client):
    respuesta = client.post(
        "/users",
        json={"name": "Carolina Fontal", "home_id": -1},
    )
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Hogar no encontrado"}


def test_create_user_without_home(client):
    respuesta = client.post(
        "/users",
        json={"name": "Carolina Fontal"},
    )
    assert respuesta.status_code == 422
    assert respuesta.json()["detail"][0]["loc"] == ["body", "home_id"]


def test_list_users(client):
    respuesta = client.get("/users")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_list_users_sorted(client, home):
    respuesta1 = client.post(
        "/users",
        json={"name": "Walther Seidel", "home_id": home.id},
    )
    respuesta2 = client.post(
        "/users",
        json={"name": "Carolina Fontal", "home_id": home.id},
    )
    respuesta3 = client.post(
        "/users",
        json={"name": "Isabella Mayor", "home_id": home.id},
    )
    sorted = client.get("/users")
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 201
    assert respuesta3.status_code == 201
    assert sorted.json()[0]["name"] == "Carolina Fontal"
    assert sorted.json()[1]["name"] == "Isabella Mayor"
    assert sorted.json()[2]["name"] == "Walther Seidel"

def test_create_category_ok(client, home):
    respuesta = client.post(
        "/categories",
        json={"name": "Compras", "home_id": home.id},
    )
    assert respuesta.status_code == 201
    assert respuesta.json()["name"] == "Compras"
    assert respuesta.json()["home_id"] == home.id


def test_create_category_duplicated(client, home):
    respuesta1 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": home.id},
    )
    respuesta2 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": home.id},
    )
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 409
    assert respuesta2.json() == {"detail": "La categoria ya existe"}


def test_list_categories(client):
    respuesta = client.get("/categories")

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_list_categories_sorted(client, home):
    client.post(
        "/categories",
        json={"name": "Servicios", "home_id": home.id},
    )
    client.post(
        "/categories",
        json={"name": "Compras", "home_id": home.id},
    )
    client.post(
        "/categories",
        json={"name": "Ocio", "home_id": home.id},
    )
    respuesta = client.get("/categories")
    assert respuesta.json()[0]["name"] == "Compras"
    assert respuesta.json()[1]["name"] == "Ocio"
    assert respuesta.json()[2]["name"] == "Servicios"


def test_create_category_with_different_home(client, user, home):
    respuesta1 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": user.home_id},
    )
    respuesta2 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": home.id},
    )
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 201


def test_create_category_duplicated_with_home_none(client):
    respuesta1 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": None},
    )
    respuesta2 = client.post(
        "/categories",
        json={"name": "Compras", "home_id": None},
    )
    assert respuesta1.status_code == 201
    assert respuesta2.status_code == 409
    assert respuesta2.json() == {"detail": "La categoria ya existe"}

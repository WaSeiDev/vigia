def test_crear_expense_user_invalid(client):
    respuesta = client.post(
        "/expenses",
        json={"amount": 150, "currency": "EUR", "user_id": -1, "category_id": 1},
    )
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Usuario no encontrado"}


def test_crear_expense_category_invalid(client, user):
    respuesta = client.post(
        "/expenses",
        json={"amount": 150, "currency": "EUR", "user_id": user.id, "category_id": 0},
    )
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Categoría no encontrada"}


def test_crear_expense_with_invalid_currency(client, user, category):
    respuesta = client.post(
        "/expenses",
        json={
            "amount": 150,
            "currency": "EU",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    assert respuesta.status_code == 422


def test_create_valid_expense(client, user, category):
    respuesta = client.post(
        "/expenses",
        json={
            "amount": 150,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    assert respuesta.status_code == 201
    assert respuesta.json()["amount"] == "150.0000"
    assert respuesta.json()["user_id"] == user.id
    assert respuesta.json()["category_id"] == category.id
    assert respuesta.json()["currency"] == "EUR"
    assert "id" in respuesta.json()


def test_health(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"message": "Hello World"}

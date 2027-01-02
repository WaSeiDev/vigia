from pytest import param


def test_create_expense_user_invalid(client):
    respuesta = client.post(
        "/expenses",
        json={"amount": 150, "currency": "EUR", "user_id": -1, "category_id": 1},
    )
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Usuario no encontrado"}


def test_create_expense_category_invalid(client, user):
    respuesta = client.post(
        "/expenses",
        json={"amount": 150, "currency": "EUR", "user_id": user.id, "category_id": 0},
    )
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Categoría no encontrada"}


def test_create_expense_with_invalid_currency(client, user, category):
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


def test_list_expenses(client):
    respuesta = client.get("/expenses")

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_list_expenses_sorted(client, user, category):
    expense1 = client.post(
        "/expenses",
        json={
            "amount": 5,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
            "expense_date": "2026-12-20T10:00:00Z",
        },
    )

    expense2 = client.post(
        "/expenses",
        json={
            "amount": 10,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
            "expense_date": "2026-12-25T10:00:00Z",
        },
    )

    expense3 = client.post(
        "/expenses",
        json={
            "amount": 7,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
            "expense_date": "2026-12-21T10:00:00Z",
        },
    )

    respuesta = client.get("/expenses")
    assert respuesta.json()[0]["id"] == expense2.json()["id"]
    assert respuesta.json()[1]["id"] == expense3.json()["id"]
    assert respuesta.json()[2]["id"] == expense1.json()["id"]


def test_list_expenses_filtered_by_user(client, user, category, home):
    user2 = client.post("/users", json={"name": "Carolina Fontal", "home_id": home.id})
    expense1 = client.post(
        "/expenses",
        json={
            "amount": 1,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    expense2 = client.post(
        "/expenses",
        json={
            "amount": 2,
            "currency": "EUR",
            "user_id": user2.json()["id"],
            "category_id": category.id,
        },
    )
    expense3 = client.post(
        "/expenses",
        json={
            "amount": 3,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    expense4 = client.post(
        "/expenses",
        json={
            "amount": 4,
            "currency": "EUR",
            "user_id": user2.json()["id"],
            "category_id": category.id,
        },
    )
    expense5 = client.post(
        "/expenses",
        json={
            "amount": 5,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    filter1 = client.get("/expenses", params={"user_id": user.id})
    filter2 = client.get("/expenses", params={"user_id": user2.json()["id"]})
    assert user2.status_code == 201
    assert expense1.status_code == 201
    assert expense2.status_code == 201
    assert expense3.status_code == 201
    assert expense4.status_code == 201
    assert expense5.status_code == 201
    assert filter1.json()[0]["amount"] == "5.0000"
    assert filter2.json()[0]["amount"] == "4.0000"
    assert filter1.json()[1]["amount"] == "3.0000"
    assert filter2.json()[1]["amount"] == "2.0000"
    assert filter1.json()[2]["amount"] == "1.0000"


def test_list_expenses_filtered_by_user_without_expenses(client, user, category, home):
    user2 = client.post("/users", json={"name": "Carolina Fontal", "home_id": home.id})
    expense1 = client.post(
        "/expenses",
        json={
            "amount": 1,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    expense2 = client.post(
        "/expenses",
        json={
            "amount": 3,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    expense3 = client.post(
        "/expenses",
        json={
            "amount": 5,
            "currency": "EUR",
            "user_id": user.id,
            "category_id": category.id,
        },
    )
    filter1 = client.get("/expenses", params={"user_id": user.id})
    filter2 = client.get("/expenses", params={"user_id": user2.json()["id"]})
    assert user2.status_code == 201
    assert expense1.status_code == 201
    assert expense2.status_code == 201
    assert expense3.status_code == 201
    assert filter1.json()[0]["amount"] == "5.0000"
    assert filter1.json()[1]["amount"] == "3.0000"
    assert filter1.json()[2]["amount"] == "1.0000"
    assert filter2.json() == []

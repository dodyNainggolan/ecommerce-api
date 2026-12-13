def test_health_check(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_auth_and_product_crud(client):
    # 1. Register
    reg = client.post(
        "/register",
        json={"email": "test@example.com", "password": "password123"},
    )
    assert reg.status_code == 201
    assert reg.json()["email"] == "test@example.com"

    # 2. Login
    login = client.post(
        "/login",
        data={"username": "test@example.com", "password": "password123"},
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 3. Create Product
    create = client.post(
        "/products",
        json={"sku": "SKU-001", "name": "Mechanical Keyboard", "price": 750000, "stock": 10},
        headers=headers,
    )
    assert create.status_code == 201
    product_id = create.json()["id"]

    # 4. Get All Products
    get_all = client.get("/products", headers=headers)
    assert get_all.status_code == 200
    assert len(get_all.json()) == 1

    # 5. Delete Product
    delete = client.delete(f"/products/{product_id}", headers=headers)
    assert delete.status_code == 204
import pytest

@pytest.mark.asyncio
async def test_register_and_login_user(client):
    # Register user
    r = await client.post(
        "/auth/register",
        json={
            "email": "user1@example.com",
            "username": "user1",
            "password": "password123",
            "role": "user",
        },
    )
    assert r.status_code == 200

    # Login
    r = await client.post(
        "/auth/login",
        json={
            "email": "user1@example.com",
            "password": "password123",
        },
    )
    assert r.status_code == 200
    data = r.json()

    assert "access_token" in data
    assert "refresh_token" in data


@pytest.mark.asyncio
async def test_dashboard_user_access(client):
    # Register user
    await client.post(
        "/auth/register",
        json={
            "email": "user2@example.com",
            "username": "user2",
            "password": "password123",
            "role": "user",
        },
    )

    # Login
    r = await client.post(
        "/auth/login",
        json={
            "email": "user2@example.com",
            "password": "password123",
        },
    )
    tokens = r.json()
    access = tokens["access_token"]

    # Access dashboard
    r = await client.get(
        "/data/dashboard",
        headers={"Authorization": f"Bearer {access}"},
    )

    assert r.status_code == 200
    body = r.json()
    assert body["role"] == "user"


@pytest.mark.asyncio
async def test_admin_access_control(client):
    # Register admin
    await client.post(
        "/auth/register",
        json={
            "email": "admin1@example.com",
            "username": "admin1",
            "password": "password123",
            "role": "admin",
        },
    )

    # Login as admin
    r = await client.post(
        "/auth/login",
        json={
            "email": "admin1@example.com",
            "password": "password123",
        },
    )
    admin_access = r.json()["access_token"]

    # Admin route should succeed
    r = await client.get(
        "/data/admin",
        headers={"Authorization": f"Bearer {admin_access}"},
    )
    assert r.status_code == 200

    # Register normal user
    await client.post(
        "/auth/register",
        json={
            "email": "user3@example.com",
            "username": "user3",
            "password": "password123",
            "role": "user",
        },
    )

    # Login as user
    r = await client.post(
        "/auth/login",
        json={
            "email": "user3@example.com",
            "password": "password123",
        },
    )
    user_access = r.json()["access_token"]

    # Admin route should fail
    r = await client.get(
        "/data/admin",
        headers={"Authorization": f"Bearer {user_access}"},
    )
    assert r.status_code == 403


@pytest.mark.asyncio
async def test_refresh_and_logout(client):
    await client.post(
        "/auth/register",
        json={
            "email": "user4@example.com",
            "username": "user4",
            "password": "password123",
            "role": "user",
        },
    )

    r = await client.post(
        "/auth/login",
        json={
            "email": "user4@example.com",
            "password": "password123",
        },
    )

    tokens = r.json()
    refresh = tokens["refresh_token"]

    # Refresh
    r = await client.post(
        "/auth/refresh",
        json={"refresh_token": refresh},
    )
    assert r.status_code == 200

    # Logout
    r = await client.post(
        "/auth/logout",
        json={"refresh_token": refresh},
    )
    assert r.status_code == 200
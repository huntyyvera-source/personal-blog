import pytest
from httpx import AsyncClient

BASE = "http://127.0.0.1:8000"

@pytest.mark.asyncio
async def test_register():
    async with AsyncClient(base_url=BASE) as client:
        resp = await client.post("/register", json={"username": "testuser", "password": "testpassword"})
        assert resp.status_code == 200
        assert resp.json().get("message") == "注册成功"

@pytest.mark.asyncio
async def test_login():
    async with AsyncClient(base_url=BASE) as client:
        resp = await client.post("/login", json={"username": "testuser", "password": "testpassword"})
        assert resp.status_code == 200
        assert "access_token" in resp.json()
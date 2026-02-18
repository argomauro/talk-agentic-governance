import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.asyncio
async def test_crud_task():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        # Create
        response = await ac.post("/tasks/", json={"title": "Test Task", "description": "Test Description"})
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Task"
        task_id = data["id"]

        # Read all
        response = await ac.get("/tasks/")
        assert response.status_code == 200
        assert len(response.json()) >= 1

        # Read one
        response = await ac.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["title"] == "Test Task"

        # Update
        response = await ac.put(f"/tasks/{task_id}", json={"completed": True})
        assert response.status_code == 200
        assert response.json()["completed"] is True

        # Delete
        response = await ac.delete(f"/tasks/{task_id}")
        assert response.status_code == 204

        # Read deleted
        response = await ac.get(f"/tasks/{task_id}")
        assert response.status_code == 404

import pytest
from fastapi.testclient import TestClient
from main import app
import datetime
import sqlite3

client = TestClient(app)


@pytest.mark.asyncio
async def test_create_log():
    sample_data = {
        "id" : 99999,
        "user_id" : "ggggmmm222333kkk",
        "creation_date" : datetime.datetime.now().isoformat(),
        "level" : "test"
    }
    with client:
        response = client.post("/create", json=sample_data)
        
        assert response.status_code == 200
        assert response.json() == {"message": "Log with id 99999 created successfully."}
    
@pytest.mark.asyncio
async def test_search_log():
    # Test case
    data = {
        "id": 1,
        "user_id": "gm23k",
        "creation_date": datetime.datetime.now().isoformat(),
        "level": "info"
    }
    with client:
        client.post("/create", json=data)
        response = client.get("/read", params={"user_id": "gm23k", "level": "info"})
        assert response.status_code == 200
        assert "data" in response.json()


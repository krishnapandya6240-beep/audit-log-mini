
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_pagination():
    for _ in range(2):
        client.post("/events", json={
            "org_id":"o","app_id":"a","timestamp":"t",
            "prompt":"p","response_text":"r",
            "risk_tags":["x"],"risk_score":1
        })
    r1 = client.get("/events?limit=1&offset=0").json()["items"]
    r2 = client.get("/events?limit=1&offset=1").json()["items"]
    assert len(r1)==1
    assert len(r2)==1
    assert r1[0]["event_id"] != r2[0]["event_id"]


from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_risk_tag_filter():
    client.post("/events", json={
        "org_id":"o","app_id":"a","timestamp":"t",
        "prompt":"p","response_text":"r",
        "risk_tags":["pii"],"risk_score":1
    })
    client.post("/events", json={
        "org_id":"o","app_id":"a","timestamp":"t",
        "prompt":"p","response_text":"r",
        "risk_tags":["other"],"risk_score":1
    })
    res = client.get("/events?risk_tag=pii").json()["items"]
    assert all("pii" in e["risk_tags"] for e in res)

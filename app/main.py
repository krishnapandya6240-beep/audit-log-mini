
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4
from app.database import get_conn
from app.redaction import redact

app = FastAPI()

class EventIn(BaseModel):
    org_id: str
    app_id: str
    timestamp: str
    prompt: str
    response_text: str
    risk_tags: List[str]
    risk_score: int

@app.on_event("startup")
def init_db():
    conn = get_conn()
    conn.execute("""CREATE TABLE IF NOT EXISTS events (
        event_id TEXT,
        org_id TEXT,
        app_id TEXT,
        timestamp TEXT,
        prompt TEXT,
        response TEXT,
        risk_tags TEXT,
        risk_score INTEGER
    )""")
    conn.commit()

@app.post("/events")
def create_event(e: EventIn):
    eid = f"evt_{uuid4().hex[:8]}"
    conn = get_conn()
    conn.execute(
        "INSERT INTO events VALUES (?,?,?,?,?,?,?,?)",
        (
            eid, e.org_id, e.app_id, e.timestamp,
            redact(e.prompt), redact(e.response_text),
            ",".join(e.risk_tags), e.risk_score
        )
    )
    conn.commit()
    return {"event_id": eid, "stored": True}

@app.get("/events")
def get_events(
    org_id: Optional[str] = None,
    risk_tag: Optional[str] = None,
    limit: int = 10,
    offset: int = 0
):
    conn = get_conn()
    where, params = [], []
    if org_id:
        where.append("org_id=?")
        params.append(org_id)
    if risk_tag:
        where.append("risk_tags LIKE ?")
        params.append(f"%{risk_tag}%")
    where_sql = (" WHERE " + " AND ".join(where)) if where else ""
    total = conn.execute(f"SELECT COUNT(*) FROM events{where_sql}", params).fetchone()[0]
    rows = conn.execute(
        f"SELECT * FROM events{where_sql} LIMIT ? OFFSET ?",
        params + [limit, offset]
    ).fetchall()
    items = []
    for r in rows:
        items.append({
            "event_id": r[0],
            "org_id": r[1],
            "app_id": r[2],
            "timestamp": r[3],
            "prompt_redacted": r[4],
            "response_redacted": r[5],
            "risk_tags": r[6].split(","),
            "risk_score": r[7]
        })
    return {"total": total, "items": items}


# Audit Log + Query Mini

## Project Summary
A minimal audit log service for GenAI apps. It ingests interaction events, redacts PII, stores them safely, and supports filtered queries for compliance and monitoring.

## How to Run (Docker)
```bash
docker compose up --build
```
API: http://localhost:8000  
UI: http://localhost:8501

## How to Run Tests
```bash
pytest -q
# or
docker compose run --rm api pytest -q
```

## How to Run CLI
```bash
python cli.py seed --count 25
```

## How to Use the UI
Open http://localhost:8501, enter filters (org_id, app_id, risk_tag) and click Search.

## Sample Input
```json
{
  "org_id": "acme",
  "app_id": "claims-assistant",
  "timestamp": "2026-01-06T12:00:00Z",
  "prompt": "Email test@example.com",
  "response_text": "Call 9876543210",
  "risk_tags": ["pii"],
  "risk_score": 75
}
```

## Sample Output
```json
{
  "event_id": "evt_1234abcd",
  "stored": true
}
```

## Design Notes
**Assumptions**
- Single-tenant SQLite is sufficient for MVP.

**Tradeoffs**
- Regex-based redaction is simple and deterministic.

**Limitations**
- No auth; SQLite scalability.

**Next Steps**
- Postgres, auth, indexing, async ingestion.

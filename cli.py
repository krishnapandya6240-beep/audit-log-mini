
import argparse, os, requests, sys

API_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

def seed(count: int):
    for _ in range(count):
        r = requests.post(f"{API_URL}/events", json={
            "org_id": "acme",
            "app_id": "demo",
            "timestamp": "2026-01-01T00:00:00Z",
            "prompt": "email a@b.com",
            "response_text": "call 9876543210",
            "risk_tags": ["pii"],
            "risk_score": 50
        }, timeout=5)
        if r.status_code != 200:
            print("Error seeding", file=sys.stderr)
            sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("seed")
    s.add_argument("--count", type=int, required=True)
    args = parser.parse_args()
    if args.cmd == "seed":
        seed(args.count)

if __name__ == "__main__":
    main()

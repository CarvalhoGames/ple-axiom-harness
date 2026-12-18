import json
import urllib.request

base_url = "http://127.0.0.1:8080"

with urllib.request.urlopen(f"{base_url}/health", timeout=5) as resp:
    print("GET /health ->", resp.status)
    print(json.dumps(json.loads(resp.read().decode("utf-8")), indent=2, ensure_ascii=False))

payload = {
    "prompt": "Estrutural: esforço axial de -120 kN em pilar de concreto armado.",
    "max_retries": 2,
}
req = urllib.request.Request(
    f"{base_url}/run",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=15) as resp:
    print("\nPOST /run ->", resp.status)
    print(json.dumps(json.loads(resp.read().decode("utf-8")), indent=2, ensure_ascii=False))
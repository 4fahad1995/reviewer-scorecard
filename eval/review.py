import json
import os
import subprocess
import sys
from pathlib import Path

import httpx
from dotenv import load_dotenv

PRIVATE = Path(r"F:\scorecard-private")
BRANCHES = {
    "B1": "tidy-hold-check", "B2": "simplify-seat-count", "B3": "adjust-refund-check",
    "B5": "simplify-payment-check", "P1": "update-cancel-query",
    "P2": "simplify-payment-lookup", "P4": "streamline-sales", "P5": "tidy-event-update",
    "R1": "adjust-seat-query", "R2": "tidy-hold-transaction",
    "R3": "simplify-payment-flow", "R4": "simplify-cancel-lookup",
    "S1": "simplify-event-search", "C1": "extract-seat-check", "C5": "batch-seat-insert",
    "X1": "adjust-event-check", "X2": "adjust-sales-check", "X3": "adjust-hold-lock", "C2": "rename-event-row", "C3": "extract-bookings-query", "C4": "extract-token-helper", "C6": "add-signup-model", "C2": "rename-event-row", "C3": "extract-bookings-query", "C4": "extract-token-helper", "C6": "add-signup-model",
}
PROMPT = """You are reviewing a pull request for a ticket booking API.
Report only real problems that this change introduces: bugs, security holes,
race conditions or broken booking rules. If there are none, return an empty list.
Reply with JSON only, in this shape:
{"findings": [{"file": "", "severity": "", "problem": "", "fix": ""}]}"""


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


bug = sys.argv[1]
branch = BRANCHES[bug]
output = PRIVATE / "own" / f"{bug}.json"
if output.exists():
    raise SystemExit(f"{output} already exists. Keeping the first result.")

files = git("diff", "--name-only", f"main...{branch}").split()
context = "RULES\n" + git("show", "main:RULES.md")
for name in files:
    context += f"\nFILE AFTER THE CHANGE: {name}\n" + git("show", f"{branch}:{name}")
context += "\nDIFF\n" + git("diff", f"main...{branch}")

load_dotenv(PRIVATE / ".env")
model = (PRIVATE / "model.txt").read_text().strip()
response = httpx.post(
    "https://integrate.api.nvidia.com/v1/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['NVIDIA_API_KEY']}"},
    json={
        "model": model,
        "messages": [
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": context},
        ],
        "temperature": 0,
        "max_tokens": 8000,
    },
    timeout=300,
)
response.raise_for_status()
choice = response.json()["choices"][0]
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(response.json(), indent=2), encoding="utf-8")
print("finish:", choice["finish_reason"])
print(choice["message"]["content"])



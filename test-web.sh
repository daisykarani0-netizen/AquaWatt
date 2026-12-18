
#!/bin/bash

# AquaWatt website integration tests

python - <<'PY'
import json
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:8000"

def test(name, data, expected_status, expected_total=None):
    body = json.dumps(data).encode()

    request = urllib.request.Request(
        BASE + "/calculate",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request) as response:
            status = response.status
            result = json.loads(response.read())
    except urllib.error.HTTPError as error:
        status = error.code
        result = json.loads(error.read())

    passed = status == expected_status

    if expected_total is not None:
        passed = passed and result.get("total") == expected_total

    if passed:
        print("PASS:", name)
    else:
        print("FAIL:", name, status, result)

    return passed


passed = 0
total = 5

passed += test(
    "Normal calculation",
    {"water": 10, "electricity": 150, "budget": 100},
    200, 70.0
)

passed += test(
    "Zero consumption",
    {"water": 0, "electricity": 0, "budget": 100},
    200, 0.0
)

passed += test(
    "Negative input rejected",
    {"water": -1, "electricity": 150, "budget": 100},
    400
)

passed += test(
    "Invalid input rejected",
    {"water": "abc", "electricity": 150, "budget": 100},
    400
)

passed += test(
    "Missing input rejected",
    {"water": 10, "electricity": 150},
    400
)

print("-----------------------------")
print(f"Passed: {passed}/{total}")
print(f"Failed: {total - passed}/{total}")

if passed != total:
    raise SystemExit(1)
PY

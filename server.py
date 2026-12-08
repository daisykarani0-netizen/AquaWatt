
import json
import math
import re
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class AquaWattHandler(SimpleHTTPRequestHandler):

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_POST(self):

        if self.path != "/calculate":
            self.send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 10000:
                raise ValueError("Invalid request size.")

            data = json.loads(self.rfile.read(length))

            water = float(data["water"])
            electricity = float(data["electricity"])
            budget = float(data["budget"])

            values = [water, electricity, budget]

            if not all(math.isfinite(v) and v >= 0 for v in values):
                raise ValueError("Enter valid non-negative numbers.")

            # Run the actual C calculator inside Docker.
            result = subprocess.run(
                [
                    "docker", "run", "--rm", "aquawatt",
                    str(water),
                    str(electricity),
                    str(budget)
                ],
                capture_output=True,
                text=True,
                timeout=30
            )

            if result.returncode != 0:
                raise RuntimeError(result.stderr.strip() or "C calculator failed.")

            output = result.stdout

            # Extract the calculated values from C output.
            def extract(pattern):
                match = re.search(pattern, output)

                if not match:
                    raise RuntimeError("Could not read calculator output.")

                return float(match.group(1))

            water_cost = extract(r"Water cost: ([\d.]+) EUR")
            electricity_cost = extract(r"Electricity cost: ([\d.]+) EUR")
            total = extract(r"Total cost: ([\d.]+) EUR")
            savings = extract(r"Savings with 10% less usage: ([\d.]+) EUR")

            budget_match = re.search(
                r"(Over budget by|Remaining budget): ([\d.]+) EUR",
                output
            )

            if not budget_match:
                raise RuntimeError("Could not read budget result.")

            self.send_json(200, {
                "water_cost": water_cost,
                "electricity_cost": electricity_cost,
                "total": total,
                "savings": savings,
                "budget_status": budget_match.group(1),
                "budget_difference": float(budget_match.group(2))
            })

        except (ValueError, KeyError, json.JSONDecodeError) as error:
            self.send_json(400, {"error": str(error)})

        except (RuntimeError, subprocess.SubprocessError, OSError) as error:
            self.send_json(500, {"error": str(error)})


if __name__ == "__main__":

    server = ThreadingHTTPServer(
        ("127.0.0.1", 8000),
        AquaWattHandler
    )

    print("AquaWatt server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down AquaWatt server.")
        server.server_close()

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from pathlib import Path

from jobfeed.feed import load, search


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "jobs.json"


class JobAPIHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_error(404, "Endpoint not found")
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]

        fresher_param = params.get("fresher_only", ["true"])[0]
        fresher_only = fresher_param.lower() == "true"

        jobs = load(str(DATA_FILE))

        results = search(
            jobs,
            city=city,
            role_contains=role,
            fresher_only=fresher_only
        )

        response = json.dumps(results, indent=4).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)


if __name__ == "__main__":

    server = HTTPServer(("127.0.0.1", 8000), JobAPIHandler)

    print("Job Search API running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        server.server_close()
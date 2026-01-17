from __future__ import annotations

import random
import string
from urllib.parse import quote_plus

from locust import HttpUser, task, between


SEARCH_PATH = "/arama"


def _random_query(length: int = 14) -> str:
    # Generates a query that is very likely to yield no results
    letters = string.ascii_lowercase + string.digits
    return "zz-" + "".join(random.choice(letters) for _ in range(length))


class N11SearchUser(HttpUser):
    """
    Load test user for n11 search module (n11.com).

    We test search by sending GET requests to /arama?q=...
    This is an HTTP-level performance test (not UI/Selenium).
    """

    wait_time = between(1, 3)  # realistic pacing between searches

    def on_start(self):
        # Warm-up request to establish connection/cookies (best-effort)
        self.client.get("/")

    @task(6)
    def search_popular_keyword(self):
        # Common queries expected to return results
        q = random.choice(["iphone", "samsung", "airpods", "laptop", "parfum", "spor ayakkabi"])
        url = f"{SEARCH_PATH}?q={quote_plus(q)}"
        with self.client.get(url, name="search:popular", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"Unexpected status {r.status_code}")
                return

            # Light content sanity check (avoid brittle assertions)
            body = (r.text or "").lower()
            if "arama" not in body and "search" not in body:
                r.failure("Response does not look like a search page")

    @task(3)
    def search_no_results_query(self):
        # Random query that likely returns zero results
        q = _random_query()
        url = f"{SEARCH_PATH}?q={quote_plus(q)}"
        with self.client.get(url, name="search:no_result", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"Unexpected status {r.status_code}")

    @task(1)
    def search_special_characters(self):
        # Encoding / special character scenarios
        q = random.choice(["çikolata", "parfüm", "iphone 15 pro max", "4k tv", "+++", "%20"])
        url = f"{SEARCH_PATH}?q={quote_plus(q)}"
        with self.client.get(url, name="search:special_chars", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"Unexpected status {r.status_code}")

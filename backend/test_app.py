import unittest
from contextlib import contextmanager

from fastapi.testclient import TestClient

import app as app_module
from db import DatabaseConnectionError


class AppFallbackTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app_module.app)

    def test_dashboard_uses_fallback_when_database_is_unavailable(self):
        @contextmanager
        def failing_session():
            raise DatabaseConnectionError("database unavailable")

        original_get_session = app_module.get_session
        app_module.get_session = failing_session
        try:
            response = self.client.get("/dashboard")
        finally:
            app_module.get_session = original_get_session

        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertGreater(body["total_people"], 0)
        self.assertGreater(body["total_companies"], 0)


if __name__ == "__main__":
    unittest.main()

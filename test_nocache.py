import sys
from unittest.mock import MagicMock
import unittest

# Mocking external dependencies before importing app
sys.modules['flask'] = MagicMock()
sys.modules['flask_cors'] = MagicMock()
sys.modules['flask_sqlalchemy'] = MagicMock()
sys.modules['bcrypt'] = MagicMock()
sys.modules['pymysql'] = MagicMock()
sys.modules['pymysql.cursors'] = MagicMock()
sys.modules['werkzeug'] = MagicMock()
sys.modules['werkzeug.utils'] = MagicMock()

import app

class TestNoCache(unittest.TestCase):
    class MockResponse:
        def __init__(self, headers=None):
            self.headers = headers if headers is not None else {}

    def test_nocache_fresh_response(self):
        """Test nocache on a fresh response object."""
        response = self.MockResponse()
        result = app.nocache(response)

        expected_headers = {
            "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
            "Pragma": "no-cache",
            "Expires": "0"
        }

        for key, value in expected_headers.items():
            self.assertEqual(result.headers.get(key), value)

        # Ensure it returns the same object
        self.assertIs(result, response)

    def test_nocache_overwrites_headers(self):
        """Test nocache overwrites existing cache headers."""
        response = self.MockResponse(headers={
            "Cache-Control": "public, max-age=3600",
            "Pragma": "cache",
            "Expires": "3600",
            "X-Other-Header": "keep-me"
        })

        result = app.nocache(response)

        self.assertEqual(result.headers["Cache-Control"], "no-store, no-cache, must-revalidate, max-age=0")
        self.assertEqual(result.headers["Pragma"], "no-cache")
        self.assertEqual(result.headers["Expires"], "0")
        self.assertEqual(result.headers["X-Other-Header"], "keep-me")

    def test_nocache_return_type(self):
        """Test nocache returns the response object."""
        response = self.MockResponse()
        result = app.nocache(response)
        self.assertIsInstance(result, self.MockResponse)

if __name__ == "__main__":
    unittest.main()

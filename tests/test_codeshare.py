import unittest

from app import app, detect_language, highlight_code


class CodeShareTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_detection_and_escaping(self):
        self.assertEqual("python", detect_language("def greet():\n    print('hello')"))
        self.assertEqual("&lt;div&gt;&amp;", highlight_code("<div>&", "plaintext"))

    def test_routes_and_invalid_json(self):
        for route in ("/", "/compressor", "/api/languages"):
            self.assertEqual(200, self.client.get(route).status_code)
        for route in ("/api/detect", "/api/highlight", "/api/snippets"):
            self.assertEqual(400, self.client.post(route, json=["code"]).status_code)
            self.assertEqual(400, self.client.post(route, json={"code": 123}).status_code)

    def test_snippet_lifecycle_and_id_stability(self):
        def create():
            response = self.client.post("/api/snippets", json={"code": "print(1)", "language": "auto"})
            self.assertEqual(201, response.status_code)
            return response.json["snippet"]

        first, second = create(), create()
        self.assertEqual("python", first["language"])
        self.assertEqual(200, self.client.delete(f"/api/snippets/{first['id']}").status_code)
        third = create()
        self.assertNotEqual(second["id"], third["id"])
        self.assertEqual(second, self.client.get(f"/api/snippets/{second['id']}").json["snippet"])

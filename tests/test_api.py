import unittest

from app import app, snippets


class SnippetApiTests(unittest.TestCase):
    def setUp(self):
        snippets.clear()
        self.client = app.test_client()

    def test_invalid_json_and_unbounded_input_are_rejected(self):
        for data in ([], {"code": 12}, {"code": "x" * 20001}):
            self.assertEqual(self.client.post("/api/detect", json=data).status_code, 400)
        invalid = self.client.post("/api/highlight", json={"code": "text", "language": []})
        self.assertEqual(invalid.status_code, 400)

    def test_legacy_storage_uses_server_ids_and_disallows_public_deletion(self):
        payload = {"id": "client-id", "code": "print(1)", "language": "python"}
        result = self.client.post("/api/snippets", json=payload)
        self.assertEqual(result.status_code, 201)
        snippet_id = result.json["snippet"]["id"]
        self.assertNotEqual(snippet_id, payload["id"])
        self.assertEqual(self.client.delete("/api/snippets/" + snippet_id).status_code, 405)
        self.assertEqual(self.client.get("/api/snippets/" + snippet_id).status_code, 200)

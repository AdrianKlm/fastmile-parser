import requests

from fastmile_parser.router_client import RouterClient


def test_fetch_status_html_uses_https_and_verify_false(monkeypatch):
    calls = {}

    class Response:
        status_code = 200
        text = "<html>ok</html>"

        def raise_for_status(self):
            return None

    def fake_get(url, timeout, verify, auth=None):
        calls["url"] = url
        calls["timeout"] = timeout
        calls["verify"] = verify
        calls["auth"] = auth
        return Response()

    monkeypatch.setattr(requests, "get", fake_get)

    client = RouterClient("192.168.0.1", timeout=30)
    assert client.fetch_status_html() == "<html>ok</html>"
    assert calls == {
        "url": "https://192.168.0.1/status.php",
        "timeout": 30,
        "verify": False,
        "auth": None,
    }


def test_fetch_status_html_uses_basic_auth_when_credentials_are_provided(monkeypatch):
    calls = {}

    class Response:
        status_code = 200
        text = "<html>ok</html>"

        def raise_for_status(self):
            return None

    def fake_get(url, timeout, verify, auth=None):
        calls["auth"] = auth
        return Response()

    monkeypatch.setattr(requests, "get", fake_get)

    client = RouterClient(
        "192.168.0.1",
        timeout=30,
        username="admin",
        password="secret",
    )

    client.fetch_status_html()

    assert calls["auth"] == ("admin", "secret")

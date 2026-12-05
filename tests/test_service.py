import pytest
from metropolia_mcp.app import get_notification, search_notifications, web


def test_search_then_read():
    result = search_notifications("Example Studio Espoo")
    assert result["results"][0]["id"] == "demo-020"
    assert get_notification("demo-020")["body"]
    assert web.test_client().get("/sources/demo-020").status_code == 200


def test_pagination_and_validation():
    first = search_notifications(limit=20)
    second = search_notifications(limit=20, cursor=first["next_cursor"])
    assert not {r["id"] for r in first["results"]} & {r["id"] for r in second["results"]}
    with pytest.raises(ValueError):
        search_notifications(query="changed", cursor=first["next_cursor"])
    with pytest.raises(ValueError):
        get_notification("missing")
    with pytest.raises(ValueError):
        search_notifications(limit=21)


def test_unknown_dates(monkeypatch):
    from metropolia_mcp import app as service
    item = {**get_notification("demo-020"), "published_at": None}
    monkeypatch.setattr(service, "records", {item["id"]: item})
    result = search_notifications(date_from="2026-01-01")
    assert result["excluded_unknown_dates"] == 1
    assert result["results"] == []


def test_assignment_deadline_filter():
    result = search_notifications(type="assignment", date_field="due_at",
                                  date_from="2026-12-07", date_to="2026-12-09", limit=20)
    assert {row["id"] for row in result["results"]} == {
        f"demo-{i:03d}" for i in range(61, 70)
    }
    assert result["excluded_unknown_dates"] == 0
    assert get_notification("demo-061")["due_at"] == "2026-12-07T21:59:00Z"


def test_mcp_transport_accepts_both_paths():
    import json
    from starlette.testclient import TestClient
    from metropolia_mcp.app import app

    headers = {"Accept": "application/json, text/event-stream"}
    with TestClient(app, base_url="http://localhost:8000", follow_redirects=False) as client:
        for path in ("/mcp", "/mcp/"):
            response = client.post(path, headers=headers, json={
                "jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26", "capabilities": {},
                    "clientInfo": {"name": "path-regression", "version": "1"},
                },
            })
            assert response.status_code == 200
            assert "protocolVersion" in response.json()["result"]

            for name, arguments in (
                ("search_notifications", {"query": "Example Studio Espoo"}),
                ("get_notification", {"id": "demo-020"}),
            ):
                response = client.post(path, headers=headers, json={
                    "jsonrpc": "2.0", "id": 2, "method": "tools/call",
                    "params": {"name": name, "arguments": arguments},
                })
                assert response.status_code == 200
                result = response.json()["result"]
                assert not result.get("isError", False)
                content = json.loads(result["content"][0]["text"])
                if name == "search_notifications":
                    assert content["results"][0]["id"] == "demo-020"
                else:
                    assert content["id"] == "demo-020"
                    assert content["body"]
        assert client.get("/").status_code == 200
        assert client.get("/sources/demo-020").status_code == 200

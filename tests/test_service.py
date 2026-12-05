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


def test_unknown_dates():
    result = search_notifications(date_from="2026-01-01")
    assert result["excluded_unknown_dates"] == 83
    assert result["results"] == []

"""Shared source retrieval, MCP tools and Flask pages."""
import hashlib
import json
import os
import re
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from asgiref.wsgi import WsgiToAsgi
from flask import Flask, abort, render_template_string
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.routing import Mount

from metropolia_mcp.mcp.routing import MCPPathMiddleware

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000").rstrip("/")
VERSION = os.getenv("DATASET_VERSION", "demo-2026-12-05")


def load_records():
    if os.getenv("DATA_BACKEND", "json") == "firestore":
        from google.cloud import firestore
        client = firestore.Client(project=os.environ["GOOGLE_CLOUD_PROJECT"])
        return [doc.to_dict() for doc in client.collection("documents").where(
            filter=firestore.FieldFilter("dataset_version", "==", VERSION)
        ).stream()]
    return json.loads((ROOT / "data/demo/notifications.json").read_text())["records"]


records = {record["id"]: record for record in load_records()}


def source(record):
    fields = ("published_at", "updated_at", "audience", "course_id", "workspace_id", "due_at")
    return {**dict.fromkeys(fields), **record,
            "source_url": f"{BASE_URL}/sources/{record['id']}"}


mcp = FastMCP(
    "Metropolia MCP", stateless_http=True, json_response=True, streamable_http_path="/",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=os.getenv("ALLOWED_HOSTS", "localhost:*,127.0.0.1:*").split(","),
    ),
)
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)


@mcp.tool(annotations=READ_ONLY)
def get_notification(id: str) -> dict:
    """Read a full demo source by its stable ID. Unknown metadata is null."""
    if id not in records:
        raise ValueError("Unknown notification ID")
    return source(records[id])


@mcp.tool(annotations=READ_ONLY)
def search_notifications(
    query: str = "", course_id: str | None = None,
    type: Literal["announcement", "assignment"] | None = None,
    date_from: str | None = None, date_to: str | None = None,
    date_field: Literal["published_at", "due_at"] = "published_at",
    limit: int = 5, cursor: str | None = None,
) -> dict:
    """Search excerpts first, then read selected IDs. Try Finnish and English keywords.
    Dates filter known ISO dates. Unknown dates and submission states are uncertain.
    """
    from datetime import date
    if not 1 <= limit <= 20 or len(query) > 500:
        raise ValueError("Limit must be 1–20 and query at most 500 characters")
    for value in (date_from, date_to):
        if value:
            date.fromisoformat(value)
    if date_from and date_to and date_from > date_to:
        raise ValueError("Reversed date range")
    fingerprint = hashlib.sha256(json.dumps(
        [VERSION, query, course_id, type, date_from, date_to, date_field, limit]
    ).encode()).hexdigest()[:16]
    offset = 0
    if cursor:
        try:
            token, position = cursor.split(":")
            offset = int(position)
            if token != fingerprint or offset < 0:
                raise ValueError()
        except ValueError:
            raise ValueError("Invalid cursor for this search") from None
    terms = re.findall(r"\w+", query.casefold())
    matches = []
    excluded = 0
    for record in records.values():
        item = source(record)
        if course_id and item["course_id"] != course_id:
            continue
        if type and item["type"] != type:
            continue
        score = sum(3 * item["title"].casefold().count(term)
                    + item["body"].casefold().count(term) for term in terms)
        if terms and not score:
            continue
        if date_from or date_to:
            value = item[date_field]
            if not value:
                excluded += 1
                continue
            if (date_from and value[:10] < date_from) or (date_to and value[:10] > date_to):
                continue
        matches.append((score, item))
    matches.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    selected = matches[offset:offset + limit]
    return {
        "results": [{key: item[key] for key in
                     ("id", "title", "type", "published_at", "due_at", "course_id", "source_url")}
                    | {"excerpt": item["body"][:500]} for _, item in selected],
        "next_cursor": f"{fingerprint}:{offset + limit}" if offset + limit < len(matches) else None,
        "excluded_unknown_dates": excluded,
    }


@mcp.tool(annotations=READ_ONLY)
def list_courses(limit: int = 20, cursor: str | None = None) -> dict:
    """List confirmed course IDs. Empty means the corpus has no confirmed mappings."""
    if not 1 <= limit <= 20:
        raise ValueError("Limit must be 1–20")
    courses = sorted({r["course_id"] for r in records.values() if r.get("course_id")})
    offset = int(cursor or "0")
    if offset < 0:
        raise ValueError("Invalid cursor")
    return {"courses": [{"course_id": value} for value in courses[offset:offset + limit]],
            "next_cursor": str(offset + limit) if offset + limit < len(courses) else None}


web = Flask(__name__)


@web.get("/")
def home():
    return render_template_string("""<!doctype html><title>Metropolia MCP</title>
    <main><h1>Metropolia MCP</h1><p>Student prototype for searching university announcements.</p>
    <p>Connect ChatGPT or Claude using <code>{{ base }}/mcp</code> with no authentication.</p>
    <p>Try: Find developer internships in Espoo, then read the relevant source.</p>
    <ul>{% for item in items %}<li><a href="/sources/{{ item.id }}">{{ item.title }}</a></li>{% endfor %}</ul></main>
    """, base=BASE_URL, items=records.values())


@web.get("/sources/<id>")
def page(id):
    if id not in records:
        abort(404)
    return render_template_string("""<!doctype html><title>{{ item.title }}</title>
    <main><a href="/">Metropolia MCP</a><h1>{{ item.title }}</h1>
    <p>{{ item.author }}</p><article style="white-space:pre-wrap">{{ item.body }}</article></main>
    """, item=source(records[id]))


@web.get("/health")
def health():
    return {"status": "ok", "records": len(records), "dataset_version": VERSION}


@asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield


app = Starlette(routes=[
    Mount("/mcp", app=mcp.streamable_http_app()),
    Mount("/", app=WsgiToAsgi(web)),
], lifespan=lifespan, middleware=[Middleware(MCPPathMiddleware)])

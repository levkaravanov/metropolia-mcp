# Architecture

## Components

```text
ChatGPT / Claude -> HTTPS /mcp -> MCP tools -> Search and data services -> Firestore
Browser          -> Flask website        -> Shared data services
```

Use the official Python MCP SDK for protocol handling. Host its ASGI application alongside Flask through `asgiref.wsgi.WsgiToAsgi`. The top-level ASGI application owns the MCP lifespan and session manager. Run an ASGI server such as Uvicorn. Confirm the exact API against a pinned stable SDK release before implementation.

The server exposes reviewed demo content without authentication. Model inference runs in the connected client. Firestore is the persistent document store for the public deployment. Firebase credentials stay server-side.

## Tools

| Tool | Inputs | Result |
|---|---|---|
| `search_notifications` | query, optional course_id/type/date_from/date_to, bounded limit and cursor | Stable IDs, titles, dates when known, excerpts, public source URLs and next cursor |
| `get_notification` | id | Full source and available metadata, with provenance |
| `list_courses` | bounded limit and cursor | Reviewed demo course mappings and next cursor |

Use explicit JSON schemas and read-only annotations. Return structured content with a compatible textual representation. Validate arguments and enforce limits in application code. Dates use ISO 8601. Unknown metadata stays null. Filters on dates exclude unknown values and disclose the number excluded where practical.

## Search

Start with metadata filters and a bounded lexical index. For semantic multilingual retrieval, add precomputed embeddings and combine lexical and vector rankings. The initial 83-object corpus can be indexed in application memory; Firestore remains the source of persisted data. The current index is loaded at process startup; restart the service after importing records or changing the dataset version. Embeddings require a separately selected model and a reproducible generation step.

Avoid re-sending the complete corpus for every user question. Tools return excerpts first, then full sources on demand. A known deadline query can use structured fields directly. Evaluate search with expected source IDs for sample questions before deciding whether embeddings are necessary.

## Data and deployment

Use a `documents` collection with stable demo IDs, source metadata, content_hash, dataset_version and provenance. Seed imports update the same document IDs. Optional embeddings include model and version metadata.

Expose one HTTPS `/mcp` endpoint plus Flask source pages and a health endpoint. Configure public host allowlists, proxy handling and request limits. Preserve MCP response types and streaming through the proxy. The demo runs on Render Free, which suspends idle instances and can take about a minute to wake.

## Official implementation references

Checked 5 December 2026.

- [MCP specification, current revision 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
- [Transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Tool schemas and responses](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Official Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [SDK ASGI integration](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/run/asgi.md)
- [SDK server execution](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/run/index.md)
- [Flask ASGI adapter](https://flask.palletsprojects.com/en/stable/deploying/asgi/)

The SDK main branch may be ahead of the published package. Protocol compatibility must be tested against both clients, including older protocol negotiation supported by the selected SDK.

## Security design

The [security document](security.md) describes the public demo, existing import checks, proposed OAuth authorization and a shared sanitizing stage for search, MCP responses and source pages. Runtime sanitizing and per-student authorization are pending implementation.

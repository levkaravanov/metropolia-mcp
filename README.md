# Metropolia MCP

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-Streamable_HTTP-555555)
![Firestore](https://img.shields.io/badge/Cloud_Firestore-FFCA28?logo=firebase&logoColor=black)

A Flask-based MCP server for searching university announcements and coursework with ChatGPT and Claude. An independent student prototype using fully fictional demo data.

## Project status

The MCP server and Flask source website are deployed on Render Free using the bundled fictional JSON corpus. The public endpoint has passed SDK discovery and tool-call checks. Connections in ChatGPT and Claude remain pending.

The demo uses No authentication. Runtime sanitizing and authorization for restricted data are proposed in the security document.

## Intended workflow

Ask an AI assistant about university announcements or coursework. The assistant searches a bounded set of results, retrieves relevant source documents and answers using those sources. The MCP server provides read-only tools. ChatGPT or Claude performs the model inference.

The tools are `search_notifications`, `get_notification` and `list_courses`. The Flask website displays demo sources and the MCP endpoint. Client connection instructions are linked below.

## Documentation

- [English product requirements](docs/en/product.md)
- [Architecture and tool contracts](docs/en/architecture.md)
- [Security and proposed authorization](docs/en/security.md)
- [Setup and deployment plan](docs/en/setup.md)
- [ChatGPT connection](docs/integrations/chatgpt.md)
- [Claude connection](docs/integrations/claude.md)
- [Demo dataset and processing notes](data/demo/README.md)

## Repository layout

```text
src/metropolia_mcp/   Application package, with web, mcp, search and data modules
 data/demo/          Fictional demo corpus and provenance notes
 docs/en/            Current English implementation specification
 docs/integrations/  Client connection instructions and verification status
 docs/screenshots/   Screenshots to be added after implementation
 scripts/            Firestore import and validation script
 tests/              Focused service tests
```

## Demo data

The demo contains 83 fully fictional records: 60 announcements and 23 assignments. People, teaching content, course rules and opportunities are invented for this prototype.

Missing dates and course mappings must remain unknown or be explicitly marked as inferred or synthetic when added. The corpus represents current source objects rather than a complete notification history.

## Running the project

See [setup instructions](docs/en/setup.md) for local launch and Firestore configuration.

- [Public demo](https://metropolia-mcp.onrender.com)
- MCP endpoint — `https://metropolia-mcp.onrender.com/mcp/`

Render Free can take about a minute to wake after inactivity. The deployed service currently reads JSON. The Firestore dataset and server-side reading have been verified separately. Client screenshots will be added after testing in ChatGPT and Claude.

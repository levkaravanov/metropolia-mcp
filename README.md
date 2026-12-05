# Metropolia MCP

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-Streamable_HTTP-555555)
![Firestore](https://img.shields.io/badge/Cloud_Firestore-FFCA28?logo=firebase&logoColor=black)

A Flask-based MCP server for searching university announcements and coursework with ChatGPT and Claude. An independent student prototype using fully fictional demo data.

## Project status

The MCP server and Flask source website are deployed on Render Free using the fictional corpus stored in Firestore. Search and full-source retrieval were verified in both ChatGPT and Claude on 5 December 2026 using MCP Python SDK 1.30.0.

The demo uses No authentication. Runtime sanitizing and authorization for restricted data are proposed in the security document.

## Intended workflow

Ask an AI assistant about university announcements or coursework. The assistant searches a bounded set of results, retrieves relevant source documents and answers using those sources. The MCP server provides read-only tools. ChatGPT or Claude performs the model inference.

The tools are `search_notifications`, `get_notification` and `list_courses`. The Flask website displays demo sources and the MCP endpoint. Client connection instructions are linked below.

## Documentation

- [English product requirements](docs/product.md)
- [Architecture and tool contracts](docs/architecture.md)
- [Security and proposed authorization](docs/security.md)
- [Setup and deployment plan](docs/setup.md)
- [ChatGPT connection](docs/integrations/chatgpt.md)
- [Claude connection](docs/integrations/claude.md)
- [Demo dataset and processing notes](data/demo/README.md)

## Repository layout

```text
src/metropolia_mcp/   Application package, with web, mcp, search and data modules
 data/demo/          Fictional demo corpus and provenance notes
 docs/               Current English implementation specification
 docs/integrations/  Client connection instructions and verification status
 docs/screenshots/   Successful ChatGPT and Claude usage
 scripts/            Firestore import and validation script
 tests/              Focused service tests
```

## Demo data

The demo contains 83 fully fictional records: 60 announcements and 23 assignments. People, teaching content, course rules and opportunities are invented for this prototype.

Missing dates and course mappings must remain unknown or be explicitly marked as inferred or synthetic when added. The corpus represents current source objects rather than a complete notification history.

## Running the project

See [setup instructions](docs/setup.md) for local launch and Firestore configuration.

- [Public demo](https://metropolia-mcp.onrender.com)
- MCP endpoint — `https://metropolia-mcp.onrender.com/mcp`

Render Free can take about a minute to wake after inactivity. The deployed service reads Firestore at startup and builds its search index in memory. Restart the service after importing changes. Public MCP search, full-source retrieval and deadline filters were verified against Firestore on 5 December 2026.

## Connect and try it

Use `https://metropolia-mcp.onrender.com/mcp` with **No authentication** in ChatGPT or **No sign-in** in Claude.

- **ChatGPT** — open **Plugins → Add → Add custom MCP server**, enter the URL and create the plugin. Open **Try in chat**. Follow the [ChatGPT connection guide](docs/integrations/chatgpt.md).
- **Claude** — open **Plugins → Add → Add custom connector**, enter the URL and choose **No sign-in**. Select **Connect**, then enable Metropolia MCP in your chat. Follow the [Claude connection guide](docs/integrations/claude.md).

Ask the connected client to search and then read a full source.

```text
Use Metropolia MCP to find developer internship announcements in Espoo.
Search first, then retrieve the full text of the most relevant source.
Return its ID, title, full original text and source link.
Use only this demo connector and answer in English.
```

The verified result is `demo-020`, **Developer internship in Espoo — Example Studio**. Both clients retrieved its full text and returned a link to the [source page](https://metropolia-mcp.onrender.com/sources/demo-020). The employer and opportunity are fictional.

### ChatGPT

![Successful search and source retrieval in ChatGPT](docs/screenshots/chatgpt-success.jpg)

### Claude

![Successful search and source retrieval in Claude](docs/screenshots/claude-success.jpg)

### Student notification briefing

A [student scenario](docs/integrations/student-scenario.md) asks for useful notifications based on a stated course and internship interests, with dates and source links. Both clients explain that the demo does not track read/unread status.

![ChatGPT student briefing with dates](docs/screenshots/chatgpt-student-briefing.jpg)

![Claude student briefing with dates](docs/screenshots/claude-student-briefing.jpg)

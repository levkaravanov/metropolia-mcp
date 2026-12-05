# Setup and deployment plan

Status — application deployed on Render Free. Search and full-source retrieval verified in ChatGPT and Claude on 5 December 2026.

## Local prerequisites

Use Python 3.11 or newer and an isolated virtual environment. The deployed service uses Python 3.13.9 and MCP SDK 1.30.0. Install the pinned dependencies from requirements.lock using the commands below.

One Uvicorn process serves the Flask website and the MCP transport. The bundled JSON backend works without Google credentials.

## Configuration

Configuration variables are listed in .env.example. Export them in the process environment. DATA_BACKEND defaults to json. Set PUBLIC_BASE_URL to the public HTTPS origin and ALLOWED_HOSTS to the service hostname when deploying.

## Seed data

Use data/demo/notifications.json as the fictional demo input. The seed command validates IDs and checks selected text patterns before upserting stable document IDs into Firestore. Keep synthetic provenance when extending the demo corpus.

## Deployment

The public demo runs on Render Free in Frankfurt using the Firestore backend.

- Website — https://metropolia-mcp.onrender.com
- MCP URL — https://metropolia-mcp.onrender.com/mcp
- Health — https://metropolia-mcp.onrender.com/health

Render Free suspends idle instances. Open the website and wait about a minute before retrying a connection that timed out. The current service accepts both /mcp and /mcp/ without redirects.

The Render build command is `pip install -r requirements.lock && pip install --no-deps -e .`. The start command is `uvicorn metropolia_mcp.app:app --host 0.0.0.0 --port $PORT`. Set PYTHON_VERSION=3.13.9, DATA_BACKEND=firestore, GOOGLE_CLOUD_PROJECT=metropolia-mcp-demo, GOOGLE_APPLICATION_CREDENTIALS=/etc/secrets/firestore-reader.json, PUBLIC_BASE_URL=https://metropolia-mcp.onrender.com and ALLOWED_HOSTS=metropolia-mcp.onrender.com.

## Verification

SDK checks cover initialization and tool calls on both MCP URL forms. The client guides record successful search and full-source retrieval in [ChatGPT](integrations/chatgpt.md) and [Claude](integrations/claude.md), with screenshots from each client.

## Implemented local launch

Create an environment with Python 3.11 or newer, then run:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.lock
.venv/bin/pip install --no-deps -e .
.venv/bin/uvicorn metropolia_mcp.app:app --host 127.0.0.1 --port 8000
```

Local tools endpoint is http://localhost:8000/mcp. Both /mcp and /mcp/ are accepted without a redirect.
The default backend reads the bundled JSON. Configuration variables are documented in
.env.example. Export variables in the process environment before launch.

For Firestore, set GOOGLE_CLOUD_PROJECT and either FIRESTORE_EMULATOR_HOST for local
development or server-side application default credentials. Run
`.venv/bin/python scripts/seed.py`, then launch with DATA_BACKEND=firestore.
The index is loaded on startup, so restart after importing a new dataset.

For public hosting set PUBLIC_BASE_URL to the HTTPS origin and ALLOWED_HOSTS to
the exact public hostname. Use /mcp/ as the connector URL. Run one Uvicorn process.
The public Render deployment reads Firestore at startup. Its separate service account has roles/datastore.viewer in metropolia-mcp-demo. Upload the service-account JSON as a Render Secret File named firestore-reader.json; never commit it. The import identity is separate and is not deployed. Restart after importing data.

On 5 December 2026, the live MCP returned the new publication timestamp for demo-020 and nine assignments due from 7 to 9 December. The deployed commit still contained undated JSON, confirming that the dated records came from Firestore.

Run focused tests with `.venv/bin/pytest`. requirements.lock pins the tested environment.

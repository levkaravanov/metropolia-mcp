# Setup and deployment plan

Status — application and dependency configuration pending.

## Local prerequisites

Use Python 3.11 or newer, subject to the pinned SDK release. Create an isolated virtual environment. Select compatible stable releases of Flask, the official MCP SDK, asgiref, an ASGI server and the Firestore server SDK, then lock dependencies in pyproject.toml and a lockfile.

Implement a minimal MCP tool and Flask page first. Verify both routes under the same ASGI host before adding database integration. A separate SDK client should discover and invoke the tool over Streamable HTTP.

## Configuration

Determine final environment variable names during implementation. Required configuration covers public base URL, dataset version, Firebase project and server credentials. Credentials must remain outside Git. Generate .env.example with the implemented configuration contract.

## Seed data

Use data/demo/notifications.json as the reviewed input candidate. Repeat privacy review before publication, enrich missing fields with provenance and validate IDs and types. Implement a repeatable import that upserts stable document IDs. Private source exports are excluded from this repository.

## Deployment

Select always-on HTTPS hosting compatible with ASGI and Streamable HTTP. Render is the current candidate. Confirm pricing and runtime behaviour when provisioning. Configure the public host allowlist and the final /mcp URL. Verify health, tool discovery, tool calls and idle-period availability.

## Verification

Run focused schema, filtering and protocol checks. Test the same live endpoint in ChatGPT and Claude, record date and SDK version, and capture screenshots. Fill in the client guides with the observed UI. Keep any unverified capability labelled pending.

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
Provisioning and actual ChatGPT/Claude verification remain pending.

Run focused tests with `.venv/bin/pytest`. requirements.lock pins the tested environment.

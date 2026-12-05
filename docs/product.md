# Product requirements

Updated 5 December 2026. This is the current implementation scope.

## Outcome

Build a Python MCP service with a Flask project website and a public HTTPS endpoint. Students connect ChatGPT or Claude to search university announcements and coursework. The repository includes reproducible setup instructions, a reviewed demo corpus and screenshots of actual client use.

## Users and scenarios

- A student searches for mobile development internships and reads the relevant conditions.
- A student finds announcements associated with a course.
- A student asks about upcoming assignment deadlines using available source data.
- A reviewer inspects the full source text behind an answer.

Unknown deadlines and submission states must be identified as unknown. The initial corpus does not support a reliable claim that an assignment is still pending for a particular student.

## First implementation

Provide `search_notifications`, `get_notification` and `list_courses`. Search returns a bounded set of excerpts. Reading a source is a separate operation. English tool descriptions explain available filters and uncertainty. The public dataset is shared demo content, with read-only operations.

The Flask website provides a project overview, source pages and instructions for both clients. A custom chat UI, server-side generative model calls, student authentication and live OMA integration belong to future work.

## Source model

Fields are `id`, `type`, `title`, `body`, `published_at`, `updated_at`, `author`, `audience`, `course_id`, `workspace_id`, `due_at`, `source_url` and `provenance`. The JSON supplies fictional source records with synthetic provenance. Enrichment must preserve unknown values. Record the provenance of each added value as extracted, inferred or synthetic. Public source links point to local demo pages, not private OMA URLs.

The current corpus has 83 fully fictional objects, including 60 announcements and 23 assignments. It does not preserve event times or historical source revisions. Future notification events should be separate records linked to their source objects.

## Acceptance

1. A public HTTPS endpoint remains accessible after idle periods.
2. ChatGPT and Claude each discover the same tools and complete search followed by source retrieval.
3. Search respects filters, limits and pagination. Unknown IDs and invalid arguments return clear errors.
4. Source pages show the text behind the result. Sources and results have stable IDs.
5. The public corpus passes another review for personal data and source-export leakage.
6. README includes actual setup steps, live URLs and separate screenshots from both clients.
7. Client compatibility is marked verified only after actual successful connections. SDK-only or API-only checks are recorded separately.

## Delivery sequence

Confirm the stable SDK and minimal Flask/ASGI integration. Review and enrich the dataset, implement import and search, expose MCP tools, then build source pages and connection instructions. Validate locally, prepare deployment, verify both clients and capture screenshots. GitHub publication and deployment follow the user's explicit delivery instructions.

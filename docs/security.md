# Security

Updated 5 December 2026. This document describes the implemented demo and the proposed design for restricted university data. Proposed controls require implementation and verification before restricted data can be connected.

## Current demo

The public service exposes 83 fully fictional records. People, teaching content, course rules and opportunities are invented. Anyone can read all records through MCP or the source website, including by following search pages or requesting known IDs.

The demo uses No authentication. There are no student sessions, OAuth endpoints or per-student access checks. The read-only tools are `search_notifications`, `get_notification` and `list_courses`. Course and date filters select results and provide no access restriction.

```text
ChatGPT / Claude -> public HTTPS /mcp/ -> tools -> shared source records
Browser         -> public Flask pages       -> shared source records
```

The Render deployment reads the fictional dataset from Firestore at startup. A dedicated service account has roles/datastore.viewer in metropolia-mcp-demo. Its key is stored in a Render Secret File outside Git; the importing identity is separate. Restart the service after changing the dataset. Model inference happens in the connected client. Source text returned by a tool becomes available to that client and its model provider.

### Implemented protections

- Render provides public HTTPS. The MCP SDK enables DNS rebinding protection and validates the Host header against ALLOWED_HOSTS. The configured SDK also rejects supplied Origin headers outside its allowed origins. These checks cover the MCP transport.
- The application bounds search and course-list results to 20 items. Search queries are limited to 500 characters and excerpts to 500 characters. These limits control response size.
- Flask templates use Jinja escaping for source titles, author names and body text.
- The seed script checks duplicate IDs and scans titles and bodies for HTTP links, www links, email addresses and numeric English Meeting ID or Passcode labels. A match aborts the import before writing.
- Firestore client rules were configured to deny reads and writes. Server libraries use Google credentials and IAM, so server access requires its own least-privilege permissions. [Firestore rules and server access](https://firebase.google.com/docs/firestore/security/rules-conditions#authentication)
- Git exclusions cover local environments, credentials and private data paths. Review newly added files before publishing.

### Current limitations

Runtime redaction is pending. The JSON backend bypasses the seed check. The current source serializer includes stored fields, so additional fields added to a record can reach a full-source tool response. HTML escaping renders content safely as text while preserving its visible information.

The seed scanner covers a limited set of patterns. Meeting credentials in other formats, bare domains, names and confidential teaching content need additional review. The application currently has no per-user rate limiting or request-body size limit configured in its own code.

Render Free suspends idle instances and has shared workspace usage limits. Cold starts can delay MCP connections. [Render Free limits](https://render.com/docs/free)

## Proposed authorization for restricted data

Use an MCP-compatible OAuth authorization service integrated with an approved university identity provider. The MCP service acts as the resource server and validates access tokens. The authorization service handles student login and consent. The institutional identity provider and access to university systems require agreement with the university. [MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

1. Advertise the authorization service through protected-resource metadata. An unauthenticated protected request receives a 401 challenge with metadata discovery information. Publish the scopes required by the service, initially a proposed `notifications:read` scope. [Protected-resource metadata](https://www.rfc-editor.org/rfc/rfc9728.html)
2. Use the authorization-code flow with PKCE and validate redirect URIs. Check token issuer, intended resource, expiry and scope. Follow the provider's token verification mechanism and support revocation or expiry of access. [OAuth security practices](https://www.rfc-editor.org/rfc/rfc9700.html)
3. Derive student identity from the verified token. Resolve course membership and document permissions on the server for every search, full-source read and course-list request. Apply permissions before ranking, pagination and counts. Keep user caches isolated and refresh permissions when membership changes.
4. Require the same access checks on source pages. Browser source links need a login flow and a secure session. Possession of a source ID never grants access.
5. Keep university API credentials and Firestore runtime credentials server-side with separate permissions. Use a read-only runtime identity and a separate import identity. Upstream credentials must remain outside MCP responses and client tokens. [MCP security practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)

Before enabling restricted data, verify missing, expired and wrong-audience tokens, insufficient scopes, cross-student document IDs, membership changes and both ChatGPT and Claude OAuth connections. Review which content the university permits an external model provider to process.

## Proposed sanitizing

For the present fictional corpus, review before publication remains the primary release control. A small deterministic sanitizer would add protection against accidentally introduced links and meeting details.

### Shared output path

Build a public source projection immediately after loading either JSON or Firestore. Use that processed view for search indexing, excerpts, full-source responses, course listings and Flask pages. Rebuild it on dataset reload.

- Select explicit output fields from the source model. Exclude unknown database fields and internal import metadata. Keep stable demo IDs and typed dates. Validate IDs used in local source URLs.
- Process all exposed free-text fields, including titles, bodies, authors and audience. Treat new text fields as requiring an explicit policy before exposure.
- Replace external links with `[link removed]`, including Markdown targets, HTML attributes, bare domains and meeting deep links. Preserve useful labels as plain text. Generate local source URLs on the server from the configured public origin.
- Remove entire meeting-access values for recognized English and Finnish meeting ID, passcode and dial-in labels. Remove email addresses. If parsing or validation fails, withhold the record and report a safe error containing its ID.
- Keep the stored source intact. Record sanitizer version and removal counts for diagnostics. Keep original values and query contents outside diagnostic logs.

Names and teaching content require editorial review. Pattern matching cannot establish whether a person is identifiable or a text is permitted for public distribution. A restricted-data version must apply authorization before producing a permitted output view.

Sanitizing also needs a separate treatment for instructions embedded in source text. Treat sources as untrusted content, keep tools read-only and constrain available operations. Prompt-injection handling requires model/client safeguards alongside the server's data policy.

### Verification before implementation is released

Test URLs with query tokens and fragments, Markdown and HTML links, Teams and Zoom links, meeting deep links, bare domains, multiline English and Finnish access details, and email addresses in metadata. Check that ordinary course scores and dates survive unchanged.

Verify identical redaction across search excerpts, full MCP responses and HTML pages for both backends. Test unknown fields, malformed records, generated local links and repeated sanitization. Confirm that errors and diagnostic logs contain no removed values. Recheck both MCP clients after changing result shapes or authentication.

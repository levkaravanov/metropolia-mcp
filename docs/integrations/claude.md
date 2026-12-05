# Connect with Claude

Status — endpoint and actual connection pending. Documentation checked 5 December 2026.

The planned connection uses the same public HTTPS /mcp URL as ChatGPT. In Claude, open Customize → Connectors → Add custom connector, enter the endpoint and choose No sign-in for the public demo. Account and workspace restrictions may affect availability. Verify the final UI on the target account.

Claude connects from Anthropic infrastructure, so the endpoint must be publicly reachable. Test search followed by full source retrieval and capture a separate screenshot.

- [Claude custom connector instructions](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)
- [Anthropic MCP connector API](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)

The Messages API is an additional integration path. An API test does not replace acceptance in the user-facing Claude client.

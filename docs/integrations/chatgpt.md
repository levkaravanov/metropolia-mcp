# Connect with ChatGPT

Verified in ChatGPT on 5 December 2026 using the public demo and MCP Python SDK 1.30.0.

## Connection settings

| Setting | Value |
|---|---|
| Name | Metropolia MCP |
| Server URL | `https://metropolia-mcp.onrender.com/mcp` |
| Authentication | No authentication |
| Transport | Streamable HTTP |

The service publishes 83 fully fictional records. The same endpoint also accepts a trailing slash. Open the [demo website](https://metropolia-mcp.onrender.com) before connecting if the free Render instance has been idle. Wait for it to respond, then retry a failed connection.

## Add the server

1. Open ChatGPT and select **Plugins** in the sidebar.
2. Open **Add** and select **Add custom MCP server**.
3. Enter **Metropolia MCP** as the name.
4. Optionally enter **Search fictional university announcements and read full sources.** as the description.
5. Paste the Server URL from the table and select **No authentication**.
6. Review the custom-server warning and confirm it if you trust this demo.
7. Select **Create as a plugin**. Complete the connection prompt if shown.
8. Open **Metropolia MCP** from the installed list and select **Try in chat**. You can also select the installed plugin with `@` in a new chat.

These labels were observed in the tested account. Account availability and workspace policy can affect access to custom MCP connections.

## Try search followed by full-source retrieval

Send this prompt with Metropolia MCP selected.

```text
Use Metropolia MCP to find developer internship announcements in Espoo.
Search first, then retrieve the full text of the most relevant source.
Return its ID, title, full original text and source link.
Use only this demo connector and answer in English.
```

The expected result is `demo-020`, **Developer internship in Espoo — Example Studio**. Its body describes a fictional employer, Python, web interfaces and teamwork. The source link should open the [demo-020 source page](https://metropolia-mcp.onrender.com/sources/demo-020).

The successful check covered search followed by full-source retrieval and a source link. Expand the activity summary above the response to inspect the work performed. All three tools are available through the connector, including `list_courses`.

## Troubleshooting

- If connecting or calling a tool times out after inactivity, open the demo website, wait about a minute and retry. Render Free suspends idle instances.
- If the plugin is missing from the chat, select it using `@` or open **Try in chat** from its plugin page.
- Keep the URL path `/mcp`. The current deployment accepts both `/mcp` and `/mcp/`.
- Use the available source data when asking about dates. Unknown dates remain `null`, and the corpus contains fictional study scenarios.

## Official references

- [OpenAI custom MCP server guide](https://developers.openai.com/api/docs/guides/custom-mcp-server)
- [Connect and test a plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt)

## Student scenario with dates

See the [student notification briefing](student-scenario.md) for a repeatable profile-based prompt, dated screenshots and read/unread limitations.

![ChatGPT student briefing with publication dates and deadlines](../screenshots/chatgpt-student-briefing.jpg)

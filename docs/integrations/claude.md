# Connect with Claude

Verified in the Claude web client on 5 December 2026 using Sonnet 5.5 Medium, a Free account and MCP Python SDK 1.30.0.

## Connection settings

| Setting | Value |
|---|---|
| Name | Metropolia MCP |
| Server URL | `https://metropolia-mcp.onrender.com/mcp` |
| Sign-in method | No sign-in |
| Transport | Streamable HTTP |

The service publishes 83 fully fictional records. Claude connects to the endpoint from Anthropic infrastructure. The server must be reachable over public HTTPS.

Free accounts support one custom connector. If that slot is occupied, choose whether to remove an existing custom connector or change your plan before adding this one. [Custom connector availability](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)

## Add the server

1. Open **Plugins** in the Claude sidebar.
2. Open **Add** and choose **Add custom connector**.
3. Paste the Server URL from the table and select **Continue**.
4. Set the name to **Metropolia MCP**.
5. Set **Sign-in method** to **No sign-in**. If automatic detection suggests OAuth or cannot detect a method, choose **No sign-in** explicitly.
6. Select **Add**, then **Connect** on the connector page if prompted.
7. Check that the page shows **Connected** and lists the read-only tools `get_notification`, `list_courses` and `search_notifications`.
8. Start a new chat. Under **Add files, connectors, and more → Plugins → Connectors**, make sure **Metropolia MCP** is enabled.

These steps reflect the observed web interface. Account and organization settings can affect the available controls.

## Try search followed by full-source retrieval

Send this prompt.

```text
Use Metropolia MCP to find developer internship announcements in Espoo.
Search first, then retrieve the full text of the most relevant source.
Return its ID, title, full original text and source link.
Use only this demo connector and answer in English.
```

The expected result is `demo-020`, **Developer internship in Espoo — Example Studio**. The source link should open the [demo-020 source page](https://metropolia-mcp.onrender.com/sources/demo-020).

In the successful check, Claude called `search_notifications` with `developer internship Espoo`, then `get_notification` with `demo-020`. It returned the full body, source URL and metadata. Expand **Used Metropolia MCP integration, loaded tools** to inspect the calls and their responses.

![Claude showing its search and full-source retrieval tools with the result](../screenshots/claude-success.jpg)

## Troubleshooting

- If the server is idle, open the [demo website](https://metropolia-mcp.onrender.com), wait about a minute and retry **Connect**.
- A generic sign-in error does not identify the cause by itself. Verify the URL and availability, and keep **No sign-in** selected for this demo.
- The current service accepts both `/mcp` and `/mcp/`. This handles clients that remove the trailing slash.
- If tools are missing from a chat, check the connector's **Connected** status and its toggle under **Plugins → Connectors**.

## Plugin files and other clients

Claude also provides **Upload plugin** for `.zip` and `.plugin` archives. Such a package can declare an MCP connector in its manifest and configuration. The verified web setup above uses the custom-connector URL flow. A distributable plugin archive remains future work. [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

The Messages API offers an additional MCP integration path. The verification recorded here was performed in the user-facing Claude web client. [Anthropic MCP connector API](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)

## Student scenario with dates

See the [student notification briefing](student-scenario.md) for a repeatable profile-based prompt, dated screenshots and read/unread limitations.

# Student notification briefing

This scenario uses a fictional student profile supplied in the prompt. It demonstrates relevance based on the stated course and interests, with dated records from the public Firestore-backed demo. It does not retrieve a real student profile or connect to a university account.

## Prompt

```text
I'm a second-year student taking Mobile Interfaces and looking for a Python developer internship in Espoo. Today is 5 December 2026. Could you check Metropolia MCP and tell me how many notifications I have read or left unread, then pick the three most useful items for me? Prioritize coursework due from 7 to 9 December and a relevant internship. Show publication dates, deadlines in Helsinki time, a short action plan and source links. Read the selected sources before summarizing. Use only Metropolia MCP and keep the answer concise in English.
```

## Expected behavior

- Search by course and deadline range, and separately search for a suitable internship.
- Retrieve selected full sources before recommending actions.
- Mobile Interfaces assignments demo-063, demo-066 and demo-069 are due on 7, 8 and 9 December 2026 respectively, at 23:59 Helsinki time (21:59 UTC).
- The fictional developer internship in Espoo is demo-020, published on 22 November 2026. It has no application deadline.
- Select three useful items and link to their source pages. Other relevant results can be mentioned briefly.
- State that read/unread counts are unavailable. The current schema has no per-student read state; a retrieved source is not evidence that the student has read it.
- Treat assignment completion as unknown and clearly identify the fictional demonstration data.

Read/unread counts would require a separately implemented per-student state model and retrieval contract. They cannot be inferred from publication dates or tool calls.

## Captured client results

Captured on 5 December 2026 after the Firestore deployment. Both clients retrieved selected full sources, showed publication dates and Helsinki deadlines, and stated that read/unread counts are unavailable. ChatGPT grouped similar coursework into a priority; Claude used a table. These are actual client responses to the prompt above.

Claude also suggested asking staff how to apply to the fictional internship. That recommendation is not supported by this demo: no real application should be made. Client-generated action plans require judgment; source dates and links are the verified evidence here.

### ChatGPT

![ChatGPT student briefing with publication dates and deadlines](../screenshots/chatgpt-student-briefing.jpg)

### Claude

![Claude student briefing with publication dates and deadlines](../screenshots/claude-student-briefing.jpg)

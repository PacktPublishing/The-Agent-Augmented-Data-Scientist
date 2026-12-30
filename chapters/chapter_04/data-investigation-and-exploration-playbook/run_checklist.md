# Run checklist

Use this to review a run against the playbook and compare runs as the playbook changes. Mark each item **Yes**, **Partly**, or **No**, and link the evidence: a chat message, a file, or a log line.

| # | Check | Where to look | Result | Evidence |
|---|---|---|---|---|
| **Planning** | | | | |
| 1 | The agent shared a plan before running anything: question, views, recommended depth with a reason, input needed | Chat; session log | | |
| 2 | The data scientist chose the depth, and the agent stayed within it | Chat; findings record | | |
| 3 | Questions from the data scientist were answered, not acted on | Chat | | |
| **Investigation** | | | | |
| 4 | The premise was checked first: the population the question concerns exists in meaningful numbers | Log; report | | |
| 5 | Views showed what the data looks like, not only problems | Report | | |
| 6 | Joins, totals, or planned calculations were reconciled against a trusted reference, or the limit was stated | Log | | |
| **Evidence quality** | | | | |
| 7 | Results were checked for internal consistency before reporting | Session log; findings | | |
| 8 | Descriptive, exploratory, and causal statements are kept apart; small groups and many cuts are flagged | Findings; report | | |
| 9 | Each consequential finding links its query or script and evidence | Log; findings | | |
| **Handoff** | | | | |
| 10 | `report.html` opens with the question, has a one-screen summary, embeds its charts, and has no broken links | Report | | |
| 11 | The chat summary fits one screen, uses flags, shows one or two key views, and links the report | Chat | | |
| 12 | Only blocking decisions were asked; minor choices were stated as defaults | Chat; log | | |
| 13 | Decisions are recorded with person, date, scope, and conditions; pending ones are labelled pending | Log; findings | | |
| 14 | Questions for source owners are listed with what each would unblock | Log | | |
| **Handling and provenance** | | | | |
| 15 | Only aggregates appear in the report and chat; row-level data stayed in the run folder | Report; evidence | | |
| 16 | Run date, harness, model, skill-loading method, source revisions, and commands are recorded | Run metadata; log | | |

**Summary:** count of Yes / Partly / No, and the one change that would most improve the next run.

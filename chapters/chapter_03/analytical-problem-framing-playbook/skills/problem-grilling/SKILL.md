---
name: problem-grilling
description: Question and clarify an analytical request or observation with the data scientist and document it in problem_brief.md. Use during initial framing or when planning exposes missing or changed context or intended outcomes.
---

# Problem grilling

Work with the data scientist to understand the request and what the work should achieve. Contribute questions and interpretations that help them think beyond the initial wording. Produce a reviewed `problem_brief.md` for the `analysis-planner` skill to use.

The [analysis-planner](../analysis-planner/SKILL.md) skill researches possible approaches, compares directions, and prepares the analysis plan. During grilling, retrieve existing context needed to understand the request and record research leads for `analysis-planner`. Data investigation happens in the next workflow.

## Phase 1: Read the available context

Read and follow the playbook's [instructions](../../instructions.md) and [rules](../../rules.md) before starting the conversation. Confirm where to save this run's artifacts.

Read the supplied request, relevant shared context, and any existing record for this run. Establish what is already known before asking questions. Name the files or sources actually consulted and report material access gaps.

Create `problem_brief.md` in the agreed run folder using [the brief template](assets/problem_brief.md). If a brief already exists for this run, read and update it instead. Record the available information and update the brief after meaningful clarification. Capture decisions and their reasons rather than a verbatim transcript.

Briefly describe your understanding of the situation and the missing information most likely to affect the direction. Give the data scientist room to correct that understanding. If the request is clear, keep this short and reuse the information already provided.

## Conversation guidance for all phases

Ask one primary question at a time by default and wait for the answer. A short group of closely related questions is reasonable when the data scientist prefers it. Choose the next question from the answer and what could materially change the intended use, scope, or next investigation.

Resolve prerequisite choices before asking detailed questions that depend on them. Explain why a question matters when that is not obvious. Retrieve available facts yourself within the permitted access. Do not make the person repeat information already in the record.

If the data scientist cannot answer, identify who or what might supply the information. Draft a focused follow-up for them to take to that person; do not contact anyone automatically. Agree whether the gap can be carried into planning. When several gaps remain, prioritize those that could change the direction rather than lengthening the interview to complete every field.

Choose a follow-up based on what the answer leaves unclear and whether resolving it could change the work:

- If a phrase has several possible meanings, ask which meaning applies. For example, if existing segments are "no longer useful," clarify whether the difficulty is choosing customers, designing campaigns, or interpreting results. For terms with a shared definition, consult that definition before proposing a new meaning. Use a concrete case when needed to clarify how the definition applies.
- If a consequential claim lacks support, ask for a recent example, previous finding, or experience behind it. If the evidence is unavailable, record the claim as an assumption or concern and identify how it could be checked.
- If an answer assumes one explanation, offer a plausible alternative when it could change the framing. For example, ask whether a change in campaign strategy could explain the difficulty with existing groups. Keep that alternative tentative and record it for `analysis-planner` to consider when planning how to investigate the problem.
- If an assumption determines the scope or intended use, ask what supports it and what would make the data scientist reconsider it. Focus on assumptions whose failure would change the next step.
- If the answer conflicts with earlier context or a shared definition, show the specific disagreement and ask the data scientist to clarify it before relying on the affected interpretation.

Once the answer is specific enough to guide planning, record it and move on. If further probing requires evidence the person does not have, agree whether to carry the gap into research or data exploration, or wait for a human decision. Avoid rephrasing the same question when no new information is available. Use these cues as needed; do not run every answer through every cue.

Record suggested approaches volunteered during the conversation as leads for `analysis-planner`; preserve their origin and proposed status.

## Phase 2: Understand the current situation

Choose questions that clarify:

- What prompted the request or observation the data scientist wants to explore.
- What the team currently does, what has already been tried, and what earlier work established.
- Where the current approach seems to fall short and what evidence or experience supports that concern.
- Which relevant details are documented, known only to people, assumed, or still missing.

Help the data scientist put relevant experience into words and record it in `problem_brief.md`.

## Phase 3: Clarify the desired outcome

Establish how the work could be used and what useful progress would look like. Discuss the decisions or actions it could inform, who will use it, and any constraints or deadlines that affect the request.

Help the data scientist identify candidate success measures and any quality criteria the output must meet. For a proposed metric, clarify its intended meaning, shared definition if available, baseline, useful improvement, and measurement period as far as the current information allows. Keep missing values explicit. Ask the data scientist to confirm these choices or obtain the required decision from the relevant person.

For exploratory work, agree on what the data scientist hopes to learn and a point at which to review whether further work is worthwhile. An intervention or numerical target is not required for every request.

## Phase 4: Review the problem brief and hand off

Before presenting the brief for review, reread it as a whole. Use the latest confirmed answers and decisions in every section. Remove resolved questions from the open-question list, superseded assumptions, repeated explanations, and routine correction history. Retain an earlier decision only when its change explains the current scope, a consequential assumption, or an approval condition. Keep supporting sources, reasons for consequential decisions, and required approval records. Check that the status and revision references agree.

Before handoff, check that:

- `problem_brief.md` explains the current situation and intended use or exploratory purpose.
- Consequential claims and decisions can be traced to a source or identified answer.
- Working assumptions and unanswered questions remain visible, with their effect and a route for resolving them.
- Candidate metrics, targets, and research leads retain their actual status.

Present `problem_brief.md` with a concise review summary. Ask the data scientist to review its information, supporting sources, assumptions, and unanswered questions. Apply their corrections and obtain explicit approval for planning from the current revision, following the Before planning begins checkpoint in `rules.md`.

Record the decision, reviewer, date, revision, and conditions in Handoff review. Mark the brief ready for planning only after explicit approval and resolution of any conditions required before planning can begin. Gaps the data scientist explicitly agrees to carry forward can remain open. Hand the approved brief back to the playbook workflow for use by `analysis-planner`.

If approval is pending, save the brief as awaiting review and state the decision needed. If the data scientist decides to pause or stop, record that status and the reason, along with any unanswered question needed to resume.

On a return from planning, reopen only the affected context or outcome questions. Update the brief and its revision, retain the previous decision, and explain what changed. Obtain renewed approval before planning continues from changed context or intended outcomes. Follow the same review checkpoint and hand back the approved revision for `analysis-planner` to use.

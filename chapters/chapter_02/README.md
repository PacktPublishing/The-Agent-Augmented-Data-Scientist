# Chapter 2: Setting Up the Analytics Playbook Stack

## Purpose

Build the shared foundation for analytical playbooks in your own organization: business and team context, data documentation, DS standards, a metric registry, and an Analytical Reviewer adapted to your team's work.

## Before you start

Return to the opportunity brief you created in Chapter 1. Prepare the shared resources needed for that workflow. If you have already completed the exercises within the chapter, bring those resources together and fill any remaining gaps.

Start by reflecting on your work: the team you belong to, the part of the business it supports, and the decisions your analyses inform. Consider where that knowledge already lives—in a team wiki, Slack discussions, emails, Word documents, or previous analyses. Gather relevant material you can share with your agent and use it, along with your own knowledge, to develop the business and team context. You do not need a complete set of documents to begin.

When you reach the metric registry, bring existing metric definitions, data documentation, and trusted queries where available. Access to the relevant data will let you check the SQL; keep any missing inputs explicit.

For definitions of project instructions, skills, specialist subagents, and other terms used in the book, see [Terms used in this book](../../docs/common-terms.md).

## Materials

### Create your own

| Resource | Use it to |
|---|---|
| [Business-context authoring guide](templates/business_context_authoring_guide.md) | Describe the relevant business, customers, products, and commercial relationships. |
| [Team-context authoring guide](templates/team_context_authoring_guide.md) | Define your team's charter and responsibilities using your business context as input. |
| [Metric-registry starter](templates/metric_registry.md) | Define foundational metrics and link their SQL. |

### Adapt these starters

| Resource | Use it to |
|---|---|
| [DS standards template](templates/DS_STANDARDS.md) | Use the supplied conventions where they fit and adapt them where your team needs something different. |
| [Analytical Reviewer](../../cascade_goods/execution/agents/analytical_reviewer.md) | Adapt a specialist review role to your team's work. |
| [Agent registry](templates/agent_registry.md) (optional) | List specialist roles, when to use them, and where to find their definitions. |

For shared Markdown guidance files, review the YAML metadata at the top and update the name, description, owner, status, and last-reviewed date for your team. Update the date when you check that the contents are accurate, even if no content changes are needed. Review context references and paths so they point to your team's resources.

### Explore the Cascade Goods example

| Resource | What it illustrates |
|---|---|
| [Business context](../../cascade_goods/context/business_context.md) and [team context](../../cascade_goods/context/team_context.md) | Populated examples of the two context documents. |
| [Analytical standards](../../cascade_goods/execution/DS_STANDARDS.md) and [agent directory](../../cascade_goods/execution/agents/README.md) | CG's working standards and analytical reviewer example. |
| [Metric registry](../../cascade_goods/context/metric_registry.md) | Shared metric definitions and links to available SQL and calculation checks. |
| [Sample `AGENTS.md`](examples/AGENTS.md) | How to tell an agent where to find shared resources and when to use them. |
| [Data and dictionary](../../cascade_goods/data/) | The example dataset, fields, and relationships. |
| [Metric SQL and runner](../../cascade_goods/execution/metrics/) and [calculation tests](../../cascade_goods/evaluation/test_metrics.py) | How CG calculates and checks its registered metrics. |

Use these examples to understand the approach. When working on your own setup, establish definitions and assumptions that fit your business. The CG documents are currently marked as drafts.

## Work through the chapter

### 1. Create your business and team context

1. Start with the [business-context guide](templates/business_context_authoring_guide.md). Attach it or paste its full contents into your agent conversation, then use its starting prompt. Establish the relevant business scope and review the resulting document.
2. Provide that business context with the [team-context guide](templates/team_context_authoring_guide.md). The agent should reuse established business information and ask about your team's charter, stakeholders, responsibilities, and working approach. An equivalent business overview can serve as input if you do not yet have a business-context file.
3. Review and approve each document before treating it as established shared context. Keep consequential unresolved points explicit.

These guides work as instructions supplied to an agent; skill installation is not required. Keep the full guide available during the conversation so the agent can follow its drafting and review guidance.

### 2. Prepare the relevant data documentation

Create data documentation for the key tables and fields needed for the workflow in your opportunity brief. Use existing documentation where available, and define the field meanings, table grain, keys and relationships, data coverage, and relevant conventions.

The CG [data dictionary](../../cascade_goods/data/data_dictionary.csv) and [data README](../../cascade_goods/data/README.md) illustrate how field definitions can sit alongside table relationships and data conventions. Organize your documentation in a form your team can maintain and make it available to the agent.

### 3. Adapt the DS standards

Start with the [DS standards template](templates/DS_STANDARDS.md). Compare it with the [Cascade Goods standards](../../cascade_goods/execution/DS_STANDARDS.md) and keep the conventions that fit your team. Share your copy with the agent alongside your business and team context. Update the tools, formatting, and working conventions where needed, along with the metadata and context links in your copy. Keep task-specific methods and review checkpoints in individual playbooks.

Suggested prompt:

> Help me adapt these analytical standards using our business and team context. Explain any changes you recommend and ask about unresolved requirements. Keep the document concise and present the proposed version for my review.

### 4. Define at least two relevant metrics

Use the [registry starter](templates/metric_registry.md) to define at least two metrics relevant to the workflow in your opportunity brief. Start with approved definitions when available. An agent can help identify candidates and clarify definitions; you review the choices and their business meaning.

For each metric, define its source, calculation, time basis, and caveats, then link to accompanying SQL for your data environment. One SQL query can return multiple metrics when their populations, sources, and reporting logic align; identify the output column for each entry. Add further metrics as you build playbooks.

Check the SQL against a small worked example or a trusted result with matching scope, and retain the expected and actual results. Readers do not need to reproduce CG's SQLite runner or Python test suite for this exercise. Automated checks can be added as calculations grow or are reused; untested queries should remain clearly marked.

Suggested prompt:

> Using our opportunity brief, business context, and team context, help me choose two metrics relevant to this workflow and populate this registry starter. Reuse approved definitions where available and ask me to resolve ambiguous choices. Inspect the data documentation before writing SQL; do not invent tables or fields. Provide the accompanying SQL and a simple way to check its results. Keep missing inputs and unvalidated calculations explicit for my review.

### 5. Adapt the Analytical Reviewer

Use the supplied [Analytical Reviewer](../../cascade_goods/execution/agents/analytical_reviewer.md), updating its context references or review instructions where your team needs something different. You can retain its responsibilities and review expectations where they already fit your work.

The [CG agent directory](../../cascade_goods/execution/agents/README.md) explains how to use the role definition. If your team uses several specialist roles, you can list them in the [agent registry](templates/agent_registry.md). Listing a role there does not configure it in your tool.

#### Set up the role as a subagent

If your tool supports delegation, give it the path to your adapted role file. For the CG example, use `cascade_goods/execution/agents/analytical_reviewer.md` from the repository root.

> Set up an Analytical Reviewer subagent for this project using the supplied analytical_reviewer.md file. Follow your tool’s current subagent setup documentation. Preserve the role’s responsibilities and boundaries, and check that its referenced files are accessible. Explain how to invoke it and confirm that it runs as a separate subagent.

Review the configuration and tool permissions. Try the reviewer on an analysis you know well. Give the main agent the original question, the work to review, the supporting evidence, and the review criteria. Ask it to delegate the review. Confirm that a separate subagent ran, check its findings against the evidence, and decide which changes to make.

If delegation is unavailable, you can ask the main agent to apply the role instructions in the same conversation. Record this as a same-session review. If the work requires an independent review, leave that step open.

See the setup guides for [Claude Code](https://code.claude.com/docs/en/sub-agents) and [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents).

### 6. Check how the agent uses the shared resources

Choose a request based on the workflow in your opportunity brief. You can name the relevant files in your prompt or use a project instruction file to tell the agent where to find them and when to read them.

If you already have a project instruction file, merge the relevant guidance from the [sample `AGENTS.md`](examples/AGENTS.md) into it. Otherwise, to try the Cascade Goods example, copy the sample to `AGENTS.md` at the root of your local companion repository. Its paths are relative to that root. For your own project, replace the CG paths and descriptions with your team's resources.

If you use project instructions, start a new session and check that your tool loads them. If it doesn't, ask the agent to read the file explicitly. See the setup guides for [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [Claude Code](https://code.claude.com/docs/en/memory).

Send your request and the following instructions together.

> Before starting the analysis, read the relevant shared resources. List the files and metric entries you consulted. Explain how the definitions and standards shape your understanding of my request. Identify any missing or conflicting information and wait for my review.

Check the response against the files. For example, if you ask how many completed orders CG received in the fourth quarter of 2025, would the agent include a completed order that was later fully refunded? The [metric registry](../../cascade_goods/context/metric_registry.md#shared-rules) counts that order. The refund reduces its monetary value. If the agent gets this wrong, check which definition it used, clarify the guidance, and try again.

## What you should have

- Business and team context reviewed for your organization, with consequential unknowns explicit.
- Data documentation covering the relevant tables, fields, relationships, coverage, and conventions.
- DS standards reviewed for your team and adapted where needed.
- At least two foundational metric entries with accompanying SQL and recorded checks, or clearly identified inputs needed to complete them.
- The supplied Analytical Reviewer reviewed for your team, with context references or instructions adapted where needed.
- A reviewed agent response showing how it understands a request using the shared resources, with corrections incorporated into the files or instructions.

Keep these reviewed resources alongside your opportunity brief for the playbooks you develop in later chapters. In Chapter 3, use the [playbook template guide](../chapter_03/templates/playbook_template_guide.md) and the [`instructions.md`](../chapter_03/templates/instructions.md) and [`rules.md`](../chapter_03/templates/rules.md) templates to define a playbook's workflow, constraints, checks, and human review requirements.

Return to the [repository guide](../../README.md) for other chapters and reusable materials.

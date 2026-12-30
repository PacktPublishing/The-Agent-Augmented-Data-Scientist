# Problem brief

## Request and status

- **Request:** Product Marketing wants to understand how customer purchasing behavior differs across order channels, and which customer groups emerge, to inform campaigns and activations that move existing store customers to Web and Mobile App.
- **Date opened:** 2026-10-24
- **Data scientist:** the data scientist running this session (name not yet recorded)
- **Stakeholder:** Product Marketing (specific contact not yet identified)
- **Revision:** r7 (r1: initial request and channel scope; r2: intended use; r3: value, adoption, and segment scope; r4: measurement horizon and CRM segment clarification; r5: two-part structure and store-customer population; r6: correction that In-Store is not a fixed comparison point; r7: first observed purchase defined as first completed order, open questions carried forward, approval recorded)
- **Status:** ready for planning (r7 approved by the data scientist, 2026-10-24; see Handoff review)
- **Artifact location:** `outputs/channel_purchasing_behavior/20261024T225901Z/` (location agreed by the data scientist, 2026-10-24)

## Current situation

- **Trigger:** Product Marketing wants to grow adoption of Web and Mobile App and focus campaigns and activations there (data scientist, 2026-10-24). No specific observation or event behind the request has been identified.
- **Business context:** CG's current growth priority is to expand website and app purchasing while continuing to serve store customers, including encouraging existing store customers to adopt digital channels, and to support a longer purchasing relationship across the product range ([business_context.md](../../../../cascade_goods/context/business_context.md), last reviewed 2026-09-19). The request appears aligned with this priority; the data scientist has not explicitly confirmed the link.
- **Existing approach and previous work:** None identified in the workspace. No previous briefs or analyses on channel behavior or current campaign approach are present. How Product Marketing currently designs Web or App campaigns is unknown.
- **Stakeholder fit:** The team charter lists Product Management, Engineering, and Product Leadership as stakeholders; Product Marketing is not listed ([team_context.md](../../../../cascade_goods/context/team_context.md), last reviewed 2026-09-19). How its requests are reviewed is not documented.

## Intended outcome

- **Scope of "channel":** The order channel, `orders.channel`: Web, Mobile App, In-Store. Confirmed by the data scientist, 2026-10-24. Web and Mobile App are the growth focus. In-Store is **not** a fixed comparison point: the work first examines movement between all three channels, then focuses on customers whose first observed purchase was In-Store (data scientist correction, 2026-10-24; replaces the r5 assumption that In-Store was the comparison point).
- **Intended use:** Inform the strategy and design of campaigns and activations that grow Web and App adoption (data scientist, 2026-10-24, stated as their understanding of Product Marketing's need).
- **Adoption (for this request):** Existing store customers moving to digital channels (Web or App). New customers starting on digital are out of scope for the adoption focus, though adoption can mean both in general (data scientist, 2026-10-24).
- **Two-part structure (proposed by the data scientist, 2026-10-24; a lead for `analysis-planner`, not yet a selected approach):**
  1. **Channel journeys:** where customers start purchasing and how they move between channels (for example in-store first then online, or online first then in-store). "Start" means the **first observed purchase** in the available history (from Jan 2024), not necessarily the first-ever purchase. The first observed purchase is the customer's **first completed order**; cancelled and pending orders do not count (data scientist, 2026-10-24).
  2. **Store-start customers:** focus on customers whose first observed purchase was In-Store. Within that group, distinguish those who have made a Web or App purchase from those who have not.
- **Digital activity without purchase:** The data scientist noted that no online purchase does not mean no online activity, and suggested distinguishing customers with digital activity but no digital purchase, if browsing or app-activity data exists (2026-10-24). **No such data is available in this workspace**: `data/` contains only customers, orders, order items, and products. `customers.preferred_device` is self-reported preference and `orders.device_type` describes orders, so neither measures non-purchase activity ([data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv)). Without that data, "no digital purchase" must be described as such, not as "no digital engagement".
- **Learning needed (data scientist's understanding):**
  1. How purchase behavior differs by channel.
  2. Which customer groups emerge from purchasing behavior. These groups could inform both a later segmentation and campaign design (data scientist, 2026-10-24). Segments have not been defined for this campaign. Overlap between these groups and the existing CRM segments may be examined if useful.
- **Value:** CG has no formal definition of value for this purpose. The data scientist agreed to use **value per customer over time, across all channels** as the working outcome (2026-10-24). This is a **proposed new metric**: its calculation, measurement window, and inclusion of refunds and margin are undefined, and it requires sign-off from Product Marketing before use. **Product Marketing approval is pending** (data scientist, 2026-10-24). Whether it applies only to this analysis or should be proposed for the shared registry is not yet decided.
- **Measurement window:** Not yet defined. The data scientist noted the window must be bounded to be measurable, and that ongoing measurement is also possible (2026-10-24).
  - **Campaign review horizon:** Not agreed with Product Marketing. Quarterly review is a **proposal** to confirm with them (data scientist, 2026-10-24).
  - **Behavior analysis:** Look at quarterly patterns and how they change, accounting for seasonality (data scientist, 2026-10-24). CG's fiscal year runs December through November, so fiscal and calendar quarters differ ([team_context.md](../../../../cascade_goods/context/team_context.md)); which quarter definition to use is not yet decided.
  - Orders cover Jan 2024 to Dec 2025 only, which limits how many customers can be followed for a full year after adoption ([data/README.md](../../../../cascade_goods/data/README.md)).
- **Users of the work:** Product Marketing; specific audience not yet known.
- **Candidate metrics (proposed, not agreed):** Registered metrics that could be compared by order channel, per [metric_registry.md](../../../../cascade_goods/context/metric_registry.md) (draft, last reviewed 2026-09-27):
  - `completed_orders`
  - `purchasing_customers`
  - `units_per_transaction`
  - `net_average_order_value`

  Registered metrics do not cover repeat purchasing, customer-level value over time, margin, category mix, or channel adoption. Any such measure would be a new proposed metric requiring agreement.
- **Baseline, target, quality criteria, review point:** Not yet discussed.

## Assumptions and open questions

| Item | Why it matters | Depends on it | Route to resolve | Carry forward? |
| --- | --- | --- | --- | --- |
| Measurement window for customer value over time; quarterly campaign review horizon is proposed but unconfirmed | Must be bounded to measure; long replacement cycles and holiday seasonality affect what a window captures; only 24 months of orders are available | Value metric definition, which customers can be observed | Data scientist to confirm with Product Marketing | Carried forward to planning (data scientist, 2026-10-24) |
| Fiscal (Dec–Nov) vs. calendar quarters | Holiday peaks fall in different quarters under each definition | Quarterly behavior comparison | Data scientist | Carried forward to planning (data scientist, 2026-10-24) |
| Calculation of customer value: net revenue vs. margin, refund treatment | Determines the proposed metric | Value metric definition | Data scientist; Product Marketing sign-off | Carried forward to planning (data scientist, 2026-10-24) |
| What counts as the "first observed purchase": first completed order, or first order of any status. `orders.is_first_order` marks the earliest order regardless of status ([data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv)), which differs from the registry's completed-purchase rule ([metric_registry.md](../../../../cascade_goods/context/metric_registry.md)) | Changes which channel a customer is assigned as their start | Part 1 and Part 2 populations | Data scientist | **Resolved (data scientist, 2026-10-24):** first completed order; cancelled and pending orders do not count. `is_first_order` is therefore not used as the start marker |
| Customers whose observed history starts in early 2024 may have bought in other channels before 2024 | "Store-start" may include customers who were already digital buyers | Interpretation of both parts | Acknowledged by data scientist; could be tested in exploration (for example comparing early vs. later starters) | Carried forward to planning (data scientist, 2026-10-24) |
| Whether browsing or app-activity data exists outside this workspace | Needed to separate digitally active non-purchasers from inactive ones | Part 2 subgroups | Data scientist; Engineering (owns instrumentation per [team_context.md](../../../../cascade_goods/context/team_context.md)) | Carried forward to planning (data scientist, 2026-10-24) |
| Existing CRM segments: the data dictionary lists `customers.customer_segment` criteria as undocumented ([data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv)). The data scientist states they use heuristics based on past purchasing frequency, spend, and recency (2026-10-24); exact rules and timing of assignment are unknown | Determines how far an overlap comparison can be interpreted; segments based on past purchasing may partly reflect the same behavior this analysis measures | Optional overlap comparison | CRM owner for exact rules | Conflict resolved (2026-10-24): no segments defined for this campaign; CRM segments are an optional comparison |
| Comparing at order grain vs. customer grain | Customers can buy in several channels; per-order and per-customer comparisons answer different questions | Approach design | Discuss once value and adoption are defined | Carried forward to planning (data scientist, 2026-10-24) |
| Possible explanation to keep open: differences between channel customers may reflect who chooses each channel, not the channel itself | If so, moving a customer to Web/App may not produce the value seen among current Web/App customers. Affects how findings can be used for campaign decisions | Interpretation, research for `analysis-planner` | Research lead for planning | Carried forward to planning (data scientist, 2026-10-24) |
| Product Marketing is outside the documented stakeholder list | May affect review arrangements and who approves definitions | Handoff, sharing | Data scientist | Carried forward to planning (data scientist, 2026-10-24) |

**Documented data considerations for later exploration (not checked):**

- Orders cover 2024-01-01 through 2025-12-31; statuses and refunds are as of the 2025-12-31 snapshot ([data/README.md](../../../../cascade_goods/data/README.md)). Recent orders may have incomplete refunds, inflating net AOV (metric registry caveat).
- Earlier purchase history is not provided, so customers' channel history before 2024 is unknown ([data/README.md](../../../../cascade_goods/data/README.md)).
- Seasonality around Black Friday and December may differ by channel ([business_context.md](../../../../cascade_goods/context/business_context.md)).
- Candidate customer attributes in `customers`: `customer_segment` (criteria undocumented), `loyalty_member`, `marketing_opt_in`, `age_band`, `region`, `acquisition_channel`, `preferred_device` ([data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv)).
- `orders.device_type` and `customers.preferred_device` are related to but distinct from order channel.
- `marketing_opt_in` may limit which customers can be reached by campaigns; relevance to be confirmed.

## Sources and decisions

**Sources consulted (2026-10-24):**

- `AGENTS.md` (original demo workspace): workspace guidance.
- [Framing playbook README](../../analytical-problem-framing-playbook/README.md), [instructions](../../analytical-problem-framing-playbook/instructions.md), [rules](../../analytical-problem-framing-playbook/rules.md) (draft, last reviewed 2026-10-21).
- [problem-grilling SKILL.md](../../analytical-problem-framing-playbook/skills/problem-grilling/SKILL.md) and brief template.
- [business_context.md](../../../../cascade_goods/context/business_context.md) (draft, 2026-09-19): channels, growth priority, channel adoption, seasonality.
- [team_context.md](../../../../cascade_goods/context/team_context.md) (draft, 2026-09-19): stakeholders, data handling (customer-level data is Confidential).
- [metric_registry.md](../../../../cascade_goods/context/metric_registry.md) (draft, 2026-09-27): candidate metrics and shared rules.
- [DS_STANDARDS.md](../../../../cascade_goods/execution/DS_STANDARDS.md) (draft, 2026-09-27): output location convention.
- [data/README.md](../../../../cascade_goods/data/README.md) and [data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv) (draft, 2026-09-27): `orders.channel` values, customer attributes, coverage, snapshot.

**Decisions and information supplied:**

- 2026-10-24, data scientist: save run artifacts in `outputs/channel_purchasing_behavior/20261024T225901Z/`.
- 2026-10-24, data scientist: "channel" means the order channel (Web, Mobile App, In-Store).
- 2026-10-24, data scientist: requester is Product Marketing; goal is to grow and focus adoption of Web and App; the work should inform campaign and activation strategy and tie back to improved value from these channels.
- 2026-10-24, data scientist: use value per customer over time as the working outcome; propose it as a new metric for Product Marketing sign-off. Reason: value has not been formally defined.
- 2026-10-24, data scientist: adoption for this request means existing store customers moving to digital.
- 2026-10-24, data scientist: customer segments are not defined yet; customer groups should come out of the purchasing-behavior work and could inform segmentation and campaigns later.
- 2026-10-24, data scientist: clarified that "no segments" refers to this campaign. Existing CRM segments use frequency, spend, and recency heuristics; overlap with groups found here may be examined if useful.
- 2026-10-24, data scientist: no campaign review horizon agreed with Product Marketing; quarterly review is a proposal to confirm. Behavior analysis should look at quarterly patterns and change, with seasonality in mind.
- 2026-10-24, data scientist: split the work into (1) channel journeys from the first observed purchase and (2) a focus on store-start customers, split by whether they have purchased digitally; add a digital-activity distinction only if activity data exists; do not treat no online purchase as no online activity.
- 2026-10-24, data scientist: In-Store is not a fixed comparison point; understand movement between channels first, then focus on store-start customers.
- 2026-10-24, data scientist: first observed purchase is the first completed order; cancelled and pending orders do not count.

**Requested sources not available:** browsing or app-activity data (not present in `data/`; existence elsewhere unknown).

**Possible shared-context update (not made; for owner review):** the data dictionary describes `customer_segment` criteria as undocumented, while the data scientist reports frequency, spend, and recency heuristics. If confirmed by the CRM owner, the data dictionary owner (Maya S) could update the description.

## Handoff review

**Decision: approved for planning. Revision r7. Reviewer: the data scientist running this session. Date: 2026-10-24.**

Review history:

- 2026-10-24: r5 presented for review. Data scientist correction: In-Store is not a fixed comparison point; understand movement between channels first, then focus on store-start customers. Applied in r6.
- 2026-10-24: r6 presented. The data scientist approved proceeding to planning, defined the first observed purchase as the first completed order (cancelled and pending orders excluded), and asked for the brief to be updated with a consistent revision number and used for planning. Applied as r7; this approval applies to r7.

Conditions and carried-forward gaps (agreed by the data scientist, 2026-10-24):

- **Product Marketing approval of the value metric is pending.** The value metric remains proposed; planning may define it, but it cannot be treated as agreed until Product Marketing signs off.
- All remaining open questions in Assumptions and open questions are carried forward to planning: value calculation and measurement window; fiscal vs. calendar quarters; missing pre-2024 history; availability of browsing or app-activity data; order vs. customer grain; self-selection as a possible explanation; Product Marketing review arrangements; exact CRM segment rules.
- No conditions must be resolved before planning begins.

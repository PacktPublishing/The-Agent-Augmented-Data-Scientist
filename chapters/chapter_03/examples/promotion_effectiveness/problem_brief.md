# Problem brief

## Request and status

- **Request:** Understand whether regular discounts generate additional purchases or discount purchases customers would have made anyway, to inform whether to maintain or change promotion usage.
- **Request owner:** Product. The data scientist/requester supplied the framing decisions in this conversation; their name has not been supplied.
- **Recorded:** 2026-10-25 (UTC).
- **Revision:** 10.
- **Status:** Ready for planning. The requester approved revision 9 with the free-shipping clarification now incorporated in revision 10 and agreed to carry the listed gaps into planning.
- **Artifact location:** `outputs/promotion_effectiveness/20261025T002543Z/`, agreed by the requester.

## Current situation

The requester reports many discounted orders and regular use of discounts across the business, rather than concern about one campaign. The prevalence of discounts has not been quantified or verified in this workflow.

The team usually reviews sales and redemptions during promotions. The requester is not aware of randomized holdouts or an evaluation of purchases caused by discounts. This does not establish that no such evidence exists. Product is the proposed contact for checking prior evaluations and promotion practices; no contact has been made.

The data documentation describes orders from 2024-01-01 through 2025-12-31, with a snapshot as of 2025-12-31. It documents order- and item-level discounts and applied promo codes, but no offer exposure, eligibility, experimental assignment, or campaign schedules. Whether these records exist elsewhere remains unknown. These are documentation-based observations, not verified properties of the source data.

## Intended outcome

### First-pass scope

- **Owner and intended user:** Product.
- **Period:** Calendar 2025, using UTC order placement dates from 2025-01-01 inclusive to 2026-01-01 exclusive.
- **Offers:** Include item-level discounts and order-level discounts, promotions, or codes. Leave free-shipping offers out of this evaluation, but retain otherwise in-scope orders that also received free shipping. Free shipping is not an order-exclusion criterion.
- **Primary learning:** Understand purchasing during promotions and assess whether purchasing patterns are consistent with purchases being brought forward from a later period.
- **Evidence boundary:** Establish what available evidence can answer. Do not assume it can identify how many purchases were genuinely additional. The eventual plan should explain the limits of the evidence and what Product would need to supply to go further.
- **Business use:** Inform future decisions about maintaining or changing promotion usage. No specific intervention or reduction in promotions has been selected.
- **Financial scope:** Focus on purchasing behavior, keeping discount costs in mind as context. Defer a full profitability assessment unless needed later; this first pass will not establish overall financial worth.

Longer-term repeat purchasing is a possible follow-up, not a first-pass objective. A post-promotion observation window may still be needed to assess purchase acceleration; its duration has not been agreed.

No numerical target, causal-effect metric, or financial threshold has been approved. Use the registry's completed-purchase definition where applicable, including customer exclusions and refunded completed orders. Exact measures and discount classification rules remain to be proposed and reviewed. Discounted-versus-undiscounted order comparisons or post-promotion declines alone would not establish causal impact.

The framing workflow's next review point is this brief. If approved, planning should produce a reviewed assessment of answerable questions, evidence limitations, and additional inputs needed from Product before downstream investigation is authorized.

## Assumptions and open questions

| Item | Why it matters and route to resolution | Status |
|---|---|---|
| Promotion timing, eligibility, exposure, targeting rules, and prior tests | Needed to define promotion periods and assess whether a credible comparison is possible. Product is the proposed source. No assumption that these records exist. | Unknown; proposed follow-up, not completed. |
| Evidence for genuinely additional purchases | Transaction records describe realized purchases but do not by themselves identify what would have happened without discounts. Planning must assess what can be answered and specify additional Product inputs. | Feasibility unresolved; no causal estimate promised. |
| Post-promotion observation window | Needed to distinguish purchase timing from additional purchasing. Documentation ends in December 2025, limiting follow-up for late-year promotions. Product context and documented data availability should inform proposed windows. | Duration and treatment of late-year promotions undecided. |
| Combined versus separate evaluation | Item-level and order-level discounts are both in scope, but evaluating them together or separately has not been selected. Orders receiving both need explicit treatment. | Open approach choice. |
| Discount classification | Separate monetary discount fields and promo codes are documented. A blank code does not establish that an order was undiscounted. Retain otherwise in-scope orders that also received free shipping, as explicitly confirmed by the requester. | Free-shipping treatment agreed; remaining classification rules pending. |
| Channel coverage | CG operates Web, Mobile App, and In-Store; no channel restriction or all-channel decision has been confirmed for this request. | Unresolved; requester can confirm. |
| Deadline and decision-maker | Could affect the depth and timing of the first pass. Product owns the request, but no individual decision-maker or deadline is specified. | Unresolved; requester or Product can supply. |
| Discount-cost context | Costs are to be kept in mind, but no cost measure or full profitability work has been agreed. | Context only; details pending. |

No data profiling, joins, calculations, models, or experiments have been performed. Source coverage, completeness, and join suitability remain unverified. The requester approved carrying all listed gaps into planning; open choices must not be treated as selected approaches.

## Sources and decisions

### Sources consulted

- **Requester, this conversation, recorded 2026-10-25 UTC:** Reported discount prevalence and evaluation practices; supplied the scope, ownership, and intended-use decisions below. Claims about current practice remain attributed to the requester.
- **`context/business_context.md`, last reviewed 2026-09-19:** Business model, channels, seasonality, and distinction between revenue and profitability. Seasonality is relevant to interpreting purchase timing, but has not been investigated here.
- **`context/team_context.md`, last reviewed 2026-09-19:** Team responsibilities and Confidential customer-data handling.
- **`execution/DS_STANDARDS.md`, last reviewed 2026-09-27:** Evidence, reproducibility, shared definitions, output-location conventions, and review requirements.
- **`context/metric_registry.md`, last reviewed 2026-09-27:** Shared purchase definitions, exclusions, UTC period rules, and refund treatment. No promotion-effectiveness definition has been approved for this run.
- **`data/README.md` and `data/data_dictionary.csv`, last reviewed 2026-09-27:** Documented coverage, snapshot, source relationships, and discount fields; no documented exposure or experimental-assignment fields.
- **`playbooks/analytical-problem-framing/README.md`, `instructions.md`, and `rules.md`:** Workflow boundaries and required human checkpoints.
- **`skills/problem-grilling/SKILL.md` and `assets/problem_brief.md`:** Framing method and brief structure.

### Decision record

All decisions below were supplied by the requester in this conversation and recorded on 2026-10-25 UTC.

- Agreed the run's artifact location.
- Confirmed Product owns the request. This resolves and supersedes the earlier conflicting Marketing reference.
- Confirmed calendar 2025 and broad discount coverage rather than one campaign.
- Included item-level and order-level discounts/promotions/codes; excluded free-shipping offers for now. Combined versus separate evaluation remains undecided.
- Selected purchasing behavior for the first pass, with discount costs as context and full profitability deferred.
- Previously expressed interest in immediate and subsequent repeat purchasing. The latest instruction narrows the first pass to purchasing during promotions and possible purchase acceleration; longer-term repeat purchasing is now a possible follow-up. This supersedes the broader first-pass scope in revision 8.
- Requested that planning explain what the evidence can answer and what Product would need to supply to investigate genuinely additional purchases further.
- Requested a cleaned-up brief for review before proceeding. No planning approval has been supplied.
- Subsequently approved revision 9 for planning with the explicit clarification that excluding free-shipping offers must not exclude orders also receiving free shipping. Agreed to carry the listed gaps into planning. Revision 10 records that clarification; no other scope changes were made.

## Handoff review

**Approved for planning with the stated clarification incorporated.** Reviewer: requester/data scientist in this conversation, name not supplied. Decision recorded 2026-10-25 UTC: “Carry the listed gaps into planning. Just make sure excluding free-shipping offers doesn’t exclude orders that also received free shipping. With that clarification recorded, I approve the brief for planning.”

The approved basis is revision 9 plus this clarification, consolidated as revision 10. The clarification is recorded in First-pass scope and Discount classification above, satisfying the approval condition. All listed gaps may be carried into planning; their answers and approach choices remain unresolved. Earlier revisions had not been approved. This approval does not authorize contacting Product or beginning data exploration.

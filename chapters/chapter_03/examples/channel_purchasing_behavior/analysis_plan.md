# Analysis plan

## Status and framing reference

- **Request:** How customers start and move between order channels and how their purchasing behavior differs, to inform Product Marketing campaigns that move existing store customers to Web and Mobile App.
- **Data scientist:** the data scientist running this session (name not yet recorded)
- **Date:** 2026-10-24
- **Plan revision:** p6 (p1: research questions; p2: verified findings; p3: research review, measures, journey representation, directions; p4: A + B selected, windows, groups, short-history handling, clustering proposed; p5: separate review addressed, plan completed; p6: initial exploration handoff limited to RP1 checks and a pause; p7: corrections on first observed purchase, refund completeness, and seasonality)
- **Status:** **approved for the stated next step** (p7, data scientist, 2026-10-24). Exploration not started.
- **Framing reference:** [problem_brief.md](problem_brief.md), revision **r7**, approved for planning by the data scientist on 2026-10-24.
- **History:** An earlier draft plan was removed from the run folder; the data scientist chose to start planning fresh from brief r7 (2026-10-24). Findings from that draft are not carried into this plan.
- **Next step (approved):** initial exploration handoff in a separate workflow: checks E1–E10, then a pause for the data scientist's review at RP1.

## Problem and current situation

See [problem_brief.md](problem_brief.md) r7. In summary:

- Product Marketing wants to grow Web and App adoption, specifically among existing store customers, and needs to understand channel purchasing behavior to design campaigns and activations.
- No previous channel analysis or current campaign approach is documented in the workspace.
- **Established in the brief:** order channel is `orders.channel` (Web, Mobile App, In-Store). In-Store is not a fixed comparison point. Order history covers Jan 2024 to Dec 2025 only. The first observed purchase is the first completed order. No browsing or app-activity data is available in the workspace.
- **Possible explanation still open:** differences between channel customers may reflect who chooses each channel rather than an effect of the channel itself. All channel and group differences in this plan are descriptive.

## Intended outcome and success criteria

- **Learning objective:** (1) how customers start and move between channels; (2) for customers whose first observed purchase was In-Store, how those who bought digitally within a defined window differ from those who did not; (3) which customer groups emerge, first from rule-based purchasing patterns, then whether clustering adds useful groups.
- **Use:** inform Product Marketing's campaign and activation design. Outputs describe customers; they do not establish which customers would respond to a campaign.
- **Users:** the data scientist, then Product Marketing.
- **Outcome measure (proposed, local to this analysis, Product Marketing approval pending):** **observed net value** per customer = sum of `orders.adjusted_revenue` over the customer's eligible completed orders within the observation window. This is merchandise value after item and order discounts and recorded refunds; it excludes shipping, tax, and margin ([data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv); consistent with the `net_average_order_value` basis in [metric_registry.md](../../../../cascade_goods/context/metric_registry.md)). Decision (data scientist, 2026-10-24): propose as a local metric; not proposed for the shared registry at this stage. Value comparisons are descriptive.
- **Behavior view:** quarterly patterns, accounting for seasonality. Calendar quarters, with a fiscal mapping if needed (data scientist, 2026-10-24).
- **Campaign review horizon:** quarterly, proposed and unconfirmed with Product Marketing.
- **Success criteria for this investigation (proposed):**
  1. Journey and store-start group outputs are produced for the agreed windows with coverage of each population reported.
  2. Each comparison separates per-order from overall measures and states its population, window, and follow-up limits.
  3. Clustering is reported as useful only if it meets the pre-agreed usefulness criteria; otherwise the rule-based groups are the result.
  4. The data scientist confirms the outputs are fit to share with Product Marketing.

## Research and directions considered

### Research questions

**Decision (data scientist, 2026-10-24):** questions match the brief. Proceed with RQ1–RQ4. In RQ3, CRM overlap is optional. In RQ4, focus on observed customer value over a defined period; lifetime-value forecasting is not needed at this stage. RQ5 stays deferred, but self-selection is retained as a caution when interpreting channel differences.

Research priority set by the data scientist (2026-10-24): channel journeys and purchasing behavior first; causal methods only if that direction is chosen. Findings to be used must be verified against original sources, including context and limitations.

| # | Question | Brief link | Priority |
| --- | --- | --- | --- |
| RQ1 | How do analyses describe and measure channel journeys: first channel, sequence of channels, transitions, and time to a second channel? | Part 1, channel journeys | High |
| RQ2 | Which purchasing-behavior dimensions differ by channel or change after digital adoption (frequency, basket value, units, category mix, discounts, returns), especially in electronics retail? | Learning 1; Part 2 | High |
| RQ3 | How are customer groups derived from purchasing behavior, and how should they be compared with existing recency, frequency, and spend segments? | Learning 2; CRM overlap | High |
| RQ4 | How is customer value over a bounded window measured in non-contractual retail, with seasonality and refunds? | Value metric; quarterly view | Medium |
| RQ5 | How can the effect of adoption be separated from who adopts? | Self-selection open question | Deferred until a causal direction is chosen |

### Findings (approved for use with qualifications; see Research review decision)

**Verification method (2026-10-24):** each finding was checked against the publisher's or author's abstract, or against the paper's text where open access, retrieved directly (publisher pages, Duke Scholars, IDEAS/RePEc, arXiv, and OpenAlex abstract records). Full texts behind paywalls were not read; this is stated per finding. Effect sizes come from other firms and establish nothing about CG. Public searches used general descriptions only.

#### RQ1: Channel journeys

| # | Finding (as stated in source) | Source and what was checked | Context | How it could apply to CG | Limits |
| --- | --- | --- | --- | --- | --- |
| J1 | Web purchasing was associated with lower subsequent purchase volumes; marketing efforts were associated with channel usage and purchase incidence; over four years a Web-oriented "migration" segment emerged with higher sales volume; the authors report ruling out that the Web only attracted already-heavy buyers. | Ansari, Mela, and Neslin (2008), *Journal of Marketing Research* 45(1), 60–76, [doi:10.1509/jmkr.45.1.060](https://doi.org/10.1509/jmkr.45.1.060). Abstract checked via [Duke Scholars](https://scholars.duke.edu/publication/1485950). | One retailer selling by catalog and Web; four years of data | Channel migration can be described as segments that emerge over time; moving online is not automatically associated with higher volume | Catalog and Web, not store and app; model-based; full text not read; dated |
| J2 | Customers' channel-choice decision process evolves from a trial stage to a post-trial stage; a minority but sizeable segment changes process within the observation period; those who change move from being highly responsive to marketing to less responsive. | Valentini, Montaguti, and Neslin (2011), *Journal of Marketing* 75(6), 72–86, [doi:10.1509/jmkg.75.6.72](https://doi.org/10.1509/jmkg.75.6.72). Abstract checked via OpenAlex. | Book retailer; replicated with durables and apparel retailers | Journeys should separate the early period after a customer's first purchase from later periods | Abstract only; does not say how quickly the change occurs in CG's categories |
| J3 | Multichannel shopping was associated with higher customer profitability in a longitudinal analysis. Time to adopt a second channel was modeled with a hazard model; frequency-related interaction characteristics had the greatest influence on second-channel adoption timing; proportion of returns had the greatest influence on third-channel timing. | Venkatesan, Kumar, and Ravishanker (2007), *Journal of Marketing* 71(2), 114–132, [doi:10.1509/jmkg.71.2.114](https://doi.org/10.1509/jmkg.71.2.114). Abstract checked via OpenAlex. | Apparel manufacturer selling through three channels | Supports "time to second channel" as a journey measure and purchase frequency as a characteristic to compare | Association, not effect; abstract only; profitability measure unknown |
| J4 | State-sequence methods describe sets of categorical sequences (aggregated views per period, longitudinal characteristics of individual sequences, pairwise dissimilarities) and support clustering of sequences. | Gabadinho et al. (2011), "Analyzing and Visualizing State Sequences in R with TraMineR", *Journal of Statistical Software* 40(4), [doi:10.18637/jss.v040.i04](https://doi.org/10.18637/jss.v040.i04). Abstract checked via OpenAlex. | Method paper | Channel state per period can be described as a sequence; transition tables are a simpler version | R package; the team stack is Python ([DS_STANDARDS.md](../../../../cascade_goods/execution/DS_STANDARDS.md)), so this plan uses transition tables |

#### RQ2: Purchasing behavior by channel and after digital adoption

| # | Finding (as stated in source) | Source and what was checked | Context | How it could apply to CG | Limits |
| --- | --- | --- | --- | --- | --- |
| B1 | After the app launch, app adopters bought 33% more frequently, bought 34% more items, and spent 37% more than non-adopters; they returned 35% more often, 35% more items, and 41% more in dollar value; net monetary value was 36% higher. Adopters' purchases rose in both online and offline channels. | Narang and Shankar (2019), *Marketing Science* 38(5), 756–772, [doi:10.1287/mksc.2019.1190](https://doi.org/10.1287/mksc.2019.1190). Published abstract checked via [IDEAS/RePEc](https://ideas.repec.org/a/inm/ormksc/v38y2019i5p756-772.html) (re-checked 2026-10-24). Context from [MSI research recap](https://msi.org/research-recap/the-effects-of-mobile-apps-on-shopper-purchases-and-product-returns-2). | Omnichannel retailer of video games, consumer electronics, and wireless services; 30 million shoppers; difference-in-differences (per MSI recap) | Closest category match to CG. Measure frequency, units, spend, and returns separately, and keep per-order and overall measures apart; track all channels | **Source discrepancy recorded below; cause not known.** Full text not accessible (HTTP 403), so exact measure definitions are unverified. Adopters self-select |
| B2 | Order rate rose as customers adopted mobile shopping; for low-spending customers, both order rate and order size rose. Mobile shoppers tended to use mobile for habitual products they had bought before; the authors suggest mobile may not suit products that need more consideration. | Wang, Malthouse, and Krishnamurthi (2015), *Journal of Retailing* 91(2), 217–234, [doi:10.1016/j.jretai.2015.01.002](https://doi.org/10.1016/j.jretai.2015.01.002). Abstract checked via [Kellogg](https://www.kellogg.northwestern.edu/faculty/research/detail/2015/on-the-go-how-mobile-shopping-affects-customer-purchase). | Internet-based grocery retailer; mobile device use, not a dedicated app | **Hypothesis H1 only:** App may suit accessories or repeat purchases more than considered items such as TVs or laptops | Grocery, a habitual category unlike CG's considered purchases; abstract only |
| B3 | Offline-only consumers who adopted online through organic adoption, COVID-19, Black Friday promotions, or a loyalty program all spent more than comparable offline-only consumers, but behavior differed by pathway: promotion-driven adopters showed patterns consistent with forward buying and lower subsequent profitability. The pre-adoption period is defined as a common period when all groups bought only in stores. The authors state that their estimates do not fully separate self-selection from causal effects. | Biswas, Yoganarasimhan, and Zhang, "Channel Adoption Pathways and Post-Adoption Behavior", [arXiv:2508.00208v2](https://arxiv.org/abs/2508.00208) (Dec 2025). Abstract, sample construction (Section 5.1), and limitations (Section 10) read in the open text. | Large Brazilian pet supplies retailer, 200+ stores, website and app | Mirrors CG's store-start focus. **Hypothesis H2 only:** customers whose first digital order falls in a promotion period or uses a `promo_code` may behave differently afterwards | Working paper, not peer reviewed; one retailer, one category, one country; CG does not record adoption reasons, so promo use is only a partial indicator |
| B4 | Multichannel shoppers bought across more product categories, purchased more frequently, and had longer tenure; they had higher revenues, share of wallet, past customer value, and likelihood of being active. | Kumar and Venkatesan (2005), *Journal of Interactive Marketing* 19(2), [doi:10.1002/dir.20034](https://doi.org/10.1002/dir.20034). Abstract checked via OpenAlex. | High-technology hardware and software manufacturer | Category breadth is a behavior dimension to compare across journeys | Correlates only; business-buyer context; dated |

**B1 source discrepancy, by type of measure (cause not known):**

| Measure | Type | Published abstract (IDEAS/RePEc) | MSI research recap |
| --- | --- | --- | --- |
| Purchase frequency | Overall (per customer) | 33% more frequently | 21% more often |
| Items bought | Overall (per customer) | 34% more items | Not reported |
| Spend | Overall (per customer) | 37% more | Not reported |
| Spend per purchase occasion | **Per order** | Not reported | 12% less |
| Return frequency | Overall (per customer) | 35% more frequently | 73% more often |
| Return value | Overall (per customer) | 41% more in dollar value | Not reported |
| Net monetary value | Overall (per customer) | 36% more | 24% more |

The two sources disagree on the measures they share (frequency, return frequency, net value). The recap's per-order figure has no counterpart in the abstract, so lower spend per order alongside higher overall spend is not by itself a contradiction. The published abstract is used.

#### RQ3: Customer groups from purchasing behavior

| # | Finding (as stated in source) | Source and what was checked | Context | How it could apply to CG | Limits |
| --- | --- | --- | --- | --- | --- |
| G1 | A model links recency, frequency, and monetary value to customer lifetime value; customers with different purchase histories can have similar future value ("iso-value" curves). | Fader, Hardie, and Lee (2005), *Journal of Marketing Research* 42(4), 415–430, [doi:10.1509/jmkr.2005.42.4.415](https://doi.org/10.1509/jmkr.2005.42.4.415). Abstract checked via OpenAlex. | Online music retailer cohort | The CRM segments use frequency, spend, and recency heuristics (data scientist). Groups built from similar inputs will partly overlap by construction, so the optional CRM comparison is a consistency check, not validation | Forecasting model, not proposed for use |
| G2 | Clustering without known labels can be evaluated with the silhouette coefficient. Agreement between two labelings can be measured with the adjusted Rand index or adjusted mutual information, which are near zero for random labelings. | [scikit-learn 1.9.1 clustering documentation](https://scikit-learn.org/stable/modules/clustering.html), clustering performance evaluation, read directly; silhouette originates in Rousseeuw (1987), [doi:10.1016/0377-0427(87)90125-7](https://doi.org/10.1016/0377-0427(87)90125-7) (not read). | Method documentation; scikit-learn is in the team stack | Separation of clusters; agreement with rule-based groups and optional CRM segments | Says nothing about usefulness for campaigns |
| G3 | Cluster stability can be assessed by resampling (bootstrap, subsetting, jittering, noise) and computing the Jaccard similarity of each original cluster to its closest resampled cluster. Guideline values: ≤ 0.5 indicates a "dissolved cluster"; ≥ 0.75 "a valid, stable cluster"; 0.6–0.75 may indicate patterns but membership is "highly doubtful"; below 0.6 clusters "should not be trusted". | Hennig (2007), *Computational Statistics & Data Analysis*, [doi:10.1016/j.csda.2006.11.025](https://doi.org/10.1016/j.csda.2006.11.025) (not read); method and guidelines read in the [fpc `clusterboot` reference](https://search.r-project.org/CRAN/refmans/fpc/html/clusterboot.html) (2026-10-24). | Method documentation | Jaccard values are used here as **stability guidance only**, not as proof that a cluster is valid or useful | R implementation; resampling written in Python with the existing stack |

#### RQ4: Observed customer value over a defined period

| # | Finding | Source and what was checked | How it could apply to CG | Limits |
| --- | --- | --- | --- | --- |
| V1 | The verified adoption studies measure value as observed purchasing over defined periods, and show that returns (B1) or profitability (B3) can move differently from gross spend. | B1, B3 above | Measure value over equal-length windows, net of refunds | Comparison groups used in those studies are **not required** here (data scientist decision); window length remains a CG decision |
| V2 | CG's registered net value uses `adjusted_revenue` (after discounts and recorded refunds); recent periods may have incomplete refunds, inflating value; compare periods with similar time for returns to be recorded. | [metric_registry.md](../../../../cascade_goods/context/metric_registry.md), `net_average_order_value` (draft, 2026-09-27) | Observed net value sums `adjusted_revenue` over the window, reusing shared rules; refunds for orders near the snapshot may be incomplete, and completeness cannot be checked with documented fields (flagged for decision) | `line_margin` is before order-level discounts and refunds, so margin is excluded |
| V3 | Purchasing peaks around Black Friday and December; a seasonal return should not be read as year-round behavior; long replacement cycles mean gaps in purchasing are normal. | [business_context.md](../../../../cascade_goods/context/business_context.md) (draft, 2026-09-19) | Equal-length windows give equal follow-up, but seasonal differences between customers who start at different times still need to be accounted for | A 12-month window is available only for customers starting by early January 2025 |

**Not carried into this plan:** an industry claim that multichannel spending gains fade within about three years (source not verified); industry surveys on multichannel spend (dated, descriptive); a hotel-chain result (no identified primary source); lifetime-value forecasting (excluded by the data scientist); causal-method sources (deferred with RQ5).

### Research review decision

**Decision (data scientist, 2026-10-24):** use findings J1–J4, B1–B4, G1–G3, and V1–V3 to develop the directions, with these qualifications:

- Clustering and its evaluation methods (G2, G3) are optional. Start with customer groups defined by straightforward purchasing patterns.
- Any quarterly journey representation must explain how it handles multiple channels in a quarter and quarters without purchases.
- An adoption-centered comparison group is not required for measuring observed value (qualifies V1).
- The category idea (B2, H1) and promotion idea (B3, H2) remain hypotheses.
- Record the B1 source discrepancy without guessing its cause, and distinguish per-order from overall measures.
- Self-selection remains a caution when interpreting channel differences.

### Directions considered

| Direction | Summary | Status |
| --- | --- | --- |
| A | Descriptive channel journeys, store-start groups, rule-based customer groups, observed value; hypotheses H1, H2 as optional checks | **Selected** (combined with B) |
| B | Behavior-based clustering of store-start customers, evaluated for separation, stability, and usefulness beyond rule-based groups; optional CRM overlap | **Selected** (combined with A) |
| C | Event-aligned before/after view of store-start customers around their first digital order | **Out of scope** |

The drafting agent's provisional recommendation (p3) was Direction A, with B and C as possible extensions.

**Decision (data scientist, 2026-10-24):** combine Directions A and B; Direction C is out of scope. Use the descriptive analysis to understand journeys and purchasing patterns, then investigate whether clustering reveals useful groups beyond the rule-based breakdown.

**Return to an alternative if:** Product Marketing needs to know how behavior changes around adoption (Direction C), or causal claims are needed (RQ5).

## Proposed investigation

### Analytical questions

1. **Journeys (all eligible customers):** where do customers start, which channels do they use within an equal-length window, how do channel states change between periods, and how long until a second channel appears?
2. **Store-start customers:** how do customers with no digital purchase within the window differ from those who bought on Web, App, or both, per order and overall, within purchase-count bands?
3. **Rule-based groups:** which straightforward purchasing patterns describe store-start customers?
4. **Clustering:** does clustering find groups that the rule-based breakdown does not, and are they useful for campaign design?
5. **Hypotheses (optional checks):** H1 category mix differs by channel, with App weighted toward accessories or repeat categories (B2). H2 store-start customers whose first digital order used a promo code or fell in the Black Friday or December period show different later behavior (B3).

### Populations and observation windows

Order data covers 2024-01-01 to 2025-12-31 ([data/README.md](../../../../cascade_goods/data/README.md)). Eligible customers and orders follow the registry's shared rules (exclusions, one-to-one customer join, completed orders, UTC placement dates, snapshot statuses and refunds). Windows are anchored on each customer's **first completed order date** (`t0`), inclusive start and exclusive end.

| Window | Definition | Eligible customers | Role |
| --- | --- | --- | --- |
| **W4** | [`t0`, `t0` + 364 days), four 91-day periods P0–P3 | `t0` on or before 2025-01-02 | Primary window for journey groups, value, and clustering; same follow-up length for every eligible customer |
| **W2** | [`t0`, `t0` + 182 days), periods P0–P1 | `t0` on or before 2025-07-03 | Coverage and sensitivity |
| **Calendar view** | Calendar quarters Q1 2024–Q4 2025 | All eligible customers | Seasonality and channel mix over time |

- **Equal follow-up, not equal seasonality.** W4 gives every eligible customer the same amount of follow-up (364 days). It does not make seasonality the same for everyone: when a customer starts determines which periods include peak months, how the holiday period falls relative to their first purchase, and which calendar year their window covers. Seasonal differences still need to be accounted for: period-level and window-level results are reported **by start quarter**, and differences between start quarters are not attributed to journeys or groups without that context.
- **Time axes:** inside windows, 91-day periods take precedence over calendar quarters. Each period also records the calendar quarter in which it starts.
- **Calendar vs. fiscal quarters:** calendar quarters are used (data scientist, 2026-10-24). Calendar Q4 contains both Black Friday and December; fiscal quarters (December–November year) place Black Friday in FQ4 and December in FQ1, and the data's first and last fiscal quarters would be partial. CG's quarterly business review uses fiscal quarters ([team_context.md](../../../../cascade_goods/context/team_context.md)), so a month-level fiscal mapping is provided if needed: FQ1 Dec–Feb, FQ2 Mar–May, FQ3 Jun–Aug, FQ4 Sep–Nov. With two years of data, the calendar view cannot separate seasonality from trend.
- **Refund completeness (flagged, decision needed):** refunds are recorded as of the 2025-12-31 snapshot, and recent orders may not yet have all refunds recorded (V2). The data documentation has no refund date field (`refund_amount`, `return_flag`, and `item_refund_amount` only; [data_dictionary.csv](../../../../cascade_goods/data/data_dictionary.csv)), so whether all refunds have come through **cannot be checked** from the available data. Refund rates by start quarter would describe recorded refunds only and would not show completeness. The data scientist decides at RP1 how to handle this, for example: confirm refund timing with the data owner; report observed net value with a stated caveat; report revenue before refunds alongside it; or limit value comparisons to orders old enough for returns to be recorded, if a return window is documented.
- **First observed purchase:** for **all** customers, `t0` is called the **first observed purchase**, not the first purchase. Customers who signed up before 2024-01-01 are likely to have purchase history before the data begins. For customers who signed up in 2024 or later, complete purchase history also **cannot be confirmed** from the available data; comparing customers who signed up at different times would not establish it. Confirming it would need source documentation or data from the data owner (route below).
- **Primary population (provisional):** customers are split into a **pre-2024 signup group** and a **2024-or-later signup group**, as a description of when they signed up, not of history completeness. Results are reported for each group and combined. Which population is primary for each output is decided by the data scientist at RP1.

### Measures

| Level | Measures | Basis |
| --- | --- | --- |
| **Per order** (averages or shares across a customer's orders) | Net average order value; units per transaction; share of orders with a promo code; share of orders with a refund; share of orders placed in November–December | Registered: `net_average_order_value`, `units_per_transaction`. Shares: **proposed**, from `orders.promo_code`, `orders.return_flag`, `orders.order_date` |
| **Overall** (per customer, within the window) | Completed orders; observed net value; number of product categories bought; channels used; active periods (periods with a purchase) | Observed net value: **proposed local metric, Product Marketing approval pending**. Others: proposed |

Comparisons between groups report per-order and overall measures side by side and within purchase-count bands, because customers with more orders have more opportunities to add channels, categories, and active periods.

### Journey representation

Each customer has one **state per 91-day period** within their window:

- **Several channels in a period:** the state is the set of channels with at least one completed order, for example "In-Store + App". Combinations are kept. For summaries they can be grouped as store only, digital only, or store and digital.
- **Periods without purchases:** an explicit "no purchase" state. Gaps are not read as the customer leaving ([business_context.md](../../../../cascade_goods/context/business_context.md)). No-purchase periods are counted separately in summaries.
- **Before `t0`:** not part of the journey.
- **Order within a period:** where sequence matters (start channel, first digital order), it is taken from order timestamps. Ties are handled per check E5.
- **Outputs:** start-channel distribution; period-to-period transition tables; share with a second channel within the window; period in which the second channel first appears (J3), reported by start quarter; early (P0–P1) vs. later (P2–P3) periods reported separately (J2).

### Journey groups (window-specific labels)

Labels name their window. W2 uses the same definitions over P0–P1 with the prefix "W2".

**All customers: W4 journey type** = start channel × channels used within W4 × purchase count:

- *Single channel, one order within W4*
- *Single channel, repeat within W4*
- *Added channel within W4*, with the full combination (for example "Web start + In-Store") and the period in which the second channel first appears.

**Store-start customers: W4 groups**

| Group | Definition |
| --- | --- |
| W4-S0 Store, one order within W4 | One completed order, In-Store |
| W4-S1 Store only, repeat within W4 | Two or more completed orders, all In-Store; **no digital purchase within W4** |
| W4-S2 Store + Web within W4 | At least one Web order, no App order |
| W4-S3 Store + App within W4 | At least one App order, no Web order |
| W4-S4 Store + Web + App within W4 | At least one Web and one App order |

- The brief asks about customers who "have made a Web or App purchase". These groups measure digital purchase **within W4**. A supplementary **"ever digital by snapshot"** flag (any Web or App completed order by 2025-12-31) is reported by start quarter to show how many W4-S0 and W4-S1 customers buy digitally after their window.
- For W4-S2 to W4-S4, the period of the first digital order is recorded.
- Describing W4-S1 alongside W4-S2 to W4-S4 is a descriptive contrast, not a comparison group.
- **Purchase-count bands (provisional):** 2, 3, 4+ orders within W4. Final bands set at RP1 from group sizes (E8).
- **Rule-based subgroups (provisional):** purchase-count band × category breadth (one vs. several categories) × holiday timing (share of orders in November–December above or below a threshold). Thresholds set at RP1.

### Customers with shorter histories

| First completed order (`t0`) | Included in | Not included in |
| --- | --- | --- |
| On or before 2025-01-02 | Start channel, W4 journeys and groups, W2, calendar view, clustering | — |
| 2025-01-03 to 2025-07-03 | Start channel, W2 journeys and groups, calendar view | W4 groups and clustering |
| After 2025-07-03 | Start channel, calendar view | Journey groups (labeled "insufficient follow-up") |

- Counts and shares in each row are reported.
- W2 results are shown by start quarter.
- For W4-eligible customers, W2 and W4 results are compared to show how much a shorter window understates channel use and value.

### Clustering

All choices below are **provisional** until RP2.

- **Population (provisional):** W4 store-start customers with two or more completed orders within W4 (W4-S1 to W4-S4). W4-S0 customers remain a rule-based group. Whether pre-2024 signups are included is decided at RP1.
- **Candidate features:** completed orders (log1p); net average order value (log1p, because fully refunded orders can give zero); units per transaction; number of categories bought; share of orders with a promo code; share of orders with a refund; share of orders in November–December; active periods.
- **Excluded from features, used to describe clusters afterwards:** channel features (so clusters can be compared with journey groups rather than rebuilding them); customer attributes (`loyalty_member`, `marketing_opt_in`, `region`, `age_band`, `acquisition_channel`).
- **Observed net value:** not a feature. Because observed net value = completed orders × net average order value exactly (both from `adjusted_revenue`, per [metric_registry.md](../../../../cascade_goods/context/metric_registry.md)), value differences between clusters follow from two clustering features by construction. Value per cluster is reported **descriptively only** and is not evidence that clusters are useful.
- **Feature selection:** check missingness, zeros, skew, and pairwise correlation (E11); where two features are highly correlated, keep the more interpretable one. Final list agreed at RP2.
- **Method:** standardize features; k-means (scikit-learn), k = 2 to 8, random seed 42 ([DS_STANDARDS.md](../../../../cascade_goods/execution/DS_STANDARDS.md)). Gaussian mixture as a sensitivity check.
- **Choice of k (provisional rule, agreed at RP2 before results are read):** among k values where every cluster meets the agreed stability guidance and minimum size, choose the k with the highest mean silhouette; prefer the smaller k when silhouette values are close. Report whether the Gaussian mixture gives similar groupings (adjusted Rand index).
- **Evaluation:**
  1. *Separation:* silhouette coefficient (G2).
  2. *Stability:* bootstrap resampling with Jaccard similarity (G3). The clusterboot guideline values are candidate thresholds for the data scientist to set at RP2. They are **stability guidance, not proof of validity or usefulness**.
  3. *Size:* minimum cluster share, set at RP2.
  4. *Interpretability:* each cluster described in one sentence from its feature profile.
- **Usefulness for campaign design (beyond the rule-based breakdown):**
  1. *Adds distinctions:* agreement (adjusted Rand index, adjusted mutual information) between clusters and the **rule-based subgroups built from the same behavior dimensions** (purchase-count band × category breadth × holiday timing). High agreement means clustering adds little.
  2. *Actionable differences:* clusters differ on dimensions a campaign can act on (category breadth, promo use, holiday timing, frequency) and on reachability (`marketing_opt_in` share, size).
  3. *Composition by journey group:* share of each cluster in W4-S1 to W4-S4. Where store-only customers resemble digital buyers on behavior, this is reported **descriptively only**. Resemblance does not establish that those customers are suitable targets or would respond. Digital buyers' features include orders after their first digital order, which limits the comparison further.
  4. *Value profile:* observed net value per cluster, descriptive only (see identity above).
  5. *Review:* the data scientist, and Product Marketing if the data scientist chooses, judge whether each cluster suggests a distinct campaign approach.
- **Stopping rule:** report and fall back to the rule-based groups if clusters fail the agreed stability or size thresholds, have weak separation, add no distinctions beyond the rule-based subgroups, or are stable but not interpretable or actionable.
- **Optional CRM overlap:** agreement between clusters and `customer_segment`, a consistency check only (G1). CRM assignment timing is unknown and may use data overlapping the window.

### Sequence, first output, and review points

The sequence below happens in a **separate data exploration and analysis workflow**, which has not started and needs the data scientist's authorization.

**Initial exploration handoff (scope of the proposed next step):** run only the checks needed for RP1, **E1–E10**, report their results to the data scientist, then **pause for the data scientist's review at RP1**. No journey outputs, group profiles, value results, clustering checks (E11–E13), or clustering are produced in the initial handoff. Later steps proceed only after the data scientist's decisions at RP1 and separate authorization.

1. **Data checks E1–E10** (RP1 checks, below), then pause.
2. **RP1, data scientist review:** after E1–E3 and E8. Decide primary population per output and inclusion of pre-2024 signups; confirm purchase-count bands and rule-based subgroup thresholds.
3. **First output:** journey summaries (start channel, transitions, time to second channel, by start quarter) and store-start group profiles (W4 groups, per-order and overall measures within purchase-count bands, ever-digital flag, observed net value labeled as proposed). Optional H1 and H2 checks.
4. **Clustering checks E11–E13**, then **RP2, data scientist review before clustering.** Agree feature list, choice-of-k rule, stability and size thresholds, and whether to proceed with clustering at all.
5. **Clustering and evaluation**, applying the stopping rule.
6. **RP3, data scientist review of clustering usefulness**, and of whether results are fit to share with Product Marketing.

**Timeline and responsibilities:** not estimated. The data scientist owns review points; the drafting agent can carry out steps 1, 3, and 5 if authorized.

**Continue, revise, or stop:** stop or revise at RP1 if data checks show the populations cannot support the windows (for example, too few W4-eligible store-start customers); skip clustering at RP2 if group sizes or features cannot support it; at RP3, use rule-based groups if clustering fails the usefulness criteria.

## Candidate data, assumptions, and open questions

### Candidate data

| Source | Information needed | Documented limitations |
| --- | --- | --- |
| `data/orders.csv` | `customer_id`, `order_timestamp`, `order_date`, `channel`, `order_status`, `adjusted_revenue`, `promo_code`, `return_flag`, `refund_amount` | Statuses and refunds as of 2025-12-31; `is_first_order` not used (includes non-completed orders) |
| `data/order_items.csv` | `order_id`, `quantity`, `category` | Orders may lack item records (registry caveat) |
| `data/customers.csv` | `customer_id`, exclusion fields (`email_domain`, `is_test_account`), `signup_date`, descriptive attributes, `customer_segment` (optional) | `customer_segment` criteria undocumented; Confidential customer-level data ([team_context.md](../../../../cascade_goods/context/team_context.md)) |

Aggregate results by default; no customer-level details shared ([DS_STANDARDS.md](../../../../cascade_goods/execution/DS_STANDARDS.md)).

### Checks for the data exploration workflow

| # | Check | Informs | Review point |
| --- | --- | --- | --- |
| E1 | `signup_date` coverage and whether it is always on or before the first order, as documented | Pre-2024 signup split | RP1 |
| E2 | Share of customers, and of W4-eligible store-start customers, in the pre-2024 signup group | Primary population | RP1 |
| E3 | Whether any documented source (data README, data owner) confirms that order history is complete for customers who signed up in 2024 or later. Comparing signup groups is **not** used for this; it cannot establish completeness | Whether "first observed purchase" could ever be read as "first purchase" for any group; if not confirmed, the "first observed" wording stays for everyone | RP1 |
| E4 | Registry eligibility checks: exclusions, one-to-one customer join, valid dates and statuses (as in the purchase-metrics runner) | All outputs | Before RP1 |
| E5 | Ties: customers with more than one completed order at the same first timestamp or date in different channels | Start channel rule | RP1 |
| E6 | Orders without item records or with partial lines | Units per transaction, categories | RP1 |
| E7 | Valid `channel` values and missing values | Journeys | Before RP1 |
| E8 | Counts for each window tier, W4 journey type, W4-S0 to W4-S4, and by purchase-count band | Bands, subgroup thresholds, clustering feasibility | RP1 |
| E9 | Confirm whether any field or source records when refunds occur, or documents a return window. The data dictionary shows none, so refund completeness is expected to be **uncheckable**; refund rates by quarter are not used as evidence of completeness | Flag for the data scientist's decision on how to handle possibly incomplete refunds in observed net value and refund shares | RP1 |
| E10 | `promo_code` blank handling; `return_flag` consistency with `refund_amount`; zero or negative `adjusted_revenue` | Per-order shares, value | RP1 |
| E11 | Feature distributions, zeros, skew, correlations for the clustering population | Feature list | RP2 |
| E12 | `marketing_opt_in` coverage | Reachability description | RP2 |
| E13 | `customer_segment` coverage (only if CRM overlap is used) | Optional CRM overlap | RP2 |

### Assumptions and edge cases

- Differences between channels and groups are descriptive; self-selection may explain them (brief r7; J1, B3).
- "First observed purchase" may not be a customer's first purchase for any customer. It is likely for pre-2024 signups and cannot be ruled out for later signups unless confirmed (E3).
- Recorded refunds may be incomplete, especially for recent orders; completeness cannot be checked with the documented fields (E9).
- Equal-length windows give equal follow-up, not equal seasonality.
- "No digital purchase" does not mean no digital activity; no activity data is available (brief r7).
- Digital purchase is measured within the window; later digital purchases are shown by the ever-digital flag only.
- More orders mean more chances to add channels and categories; purchase-count bands address this.

### Open questions carried from the brief

| Item | Status | Route | Affects |
| --- | --- | --- | --- |
| Value metric | **Proposed:** observed net value, local, net of refunds, margin excluded. Product Marketing approval pending | Data scientist to obtain Product Marketing sign-off | Labeling and sharing of value results |
| Measurement window | **Proposed:** W4 primary, W2 secondary | Data scientist approval of this plan | All window-based outputs |
| Campaign review horizon (quarterly) | Open, unconfirmed | Data scientist with Product Marketing | Whether a fiscal mapping is needed for readouts |
| Fiscal vs. calendar quarters | **Decided:** calendar, fiscal mapping if needed (data scientist, 2026-10-24) | — | Calendar view |
| Pre-2024 history | **Proposed handling:** "first observed purchase" wording for all customers; signup-group split as description only; primary population provisional | Check E3 (data owner, Maya S, per [data/README.md](../../../../cascade_goods/data/README.md)); data scientist at RP1 | Journeys, groups, clustering |
| Refund completeness | **Flagged, decision needed:** cannot be checked with documented fields | Check E9; data owner for refund timing; data scientist decides handling at RP1 | Observed net value, refund shares, net AOV |
| Order vs. customer grain | **Proposed:** customer-level windows, with per-order measures summarized per customer | Data scientist approval of this plan | Measures |
| Browsing or app-activity data | Open | Data scientist with Engineering (owns instrumentation) | Whether store-only customers can be split by digital activity |
| Self-selection | Retained as a caution; causal analysis deferred (RQ5) | Revisit only if causal claims are needed | Interpretation |
| Product Marketing review arrangements | Open | Data scientist | Who reviews outputs and the metric |
| Exact CRM segment rules | Open; CRM overlap optional | CRM owner, if overlap is used | Optional CRM comparison |

## Review and next step

### Drafting agent's review of p5 (2026-10-24)

1. **Against the brief and decisions:** checked against brief r7 (intended use, adoption meaning, first completed order, In-Store not a fixed comparison, two-part structure, value metric pending approval) and the data scientist's planning decisions (research questions, research review qualifications, A + B selection, C out of scope, review responses below). The within-window definition of digital purchase differs from the brief's wording; this is labeled and supplemented by the ever-digital flag (R5).
2. **Against evidence, definitions, and standards:** measures reuse registry definitions and shared rules; new measures are marked proposed; seeds, Python stack, and aggregate-only sharing follow [DS_STANDARDS.md](../../../../cascade_goods/execution/DS_STANDARDS.md). No causal claims; resemblance and value per cluster are descriptive.
3. **Not checked:** anything about the data itself (deferred to E1–E13); full texts of paywalled sources.

### Separate analytical review of p4 (2026-10-24)

Requested by the data scientist. Performed by a separate subagent applying [analytical_reviewer.md](../../../../cascade_goods/execution/agents/analytical_reviewer.md), with brief r7, the plan, shared context, DS standards, data documentation, and playbook rules as inputs. No data was opened or calculated.

**Reviewer checks reported:** date arithmetic for W4, W2, and Black Friday spacing correct; S0–S4 mutually exclusive and exhaustive; no unsupported causal claims; hypotheses and pending approvals keep their status. Sources behind J1–J4, B2–B4, G1–G2 not rechecked by the reviewer.

**Drafting agent's check of the reviewer's source claims:**

- The reviewer stated that the B1 figures "match" the IDEAS/RePEc abstract and the MSI recap, listing the recap's figures. Re-retrieving the IDEAS/RePEc abstract on 2026-10-24 confirmed it reports 33% / 34% / 37% / 35% / 35% / 41% / 36%, not the recap's figures. The discrepancy table stands; the reviewer's statement on this point was not adopted.
- The fpc `clusterboot` guideline values cited by the reviewer were confirmed in the documentation and are recorded in G3.

**Data scientist decisions on the review (2026-10-24):** apply wording and status corrections; keep value comparisons descriptive; describe Jaccard thresholds as stability guidance, not proof of validity; use window-specific journey labels and calendar quarters with fiscal mapping if needed; propose net value after refunds, excluding margin, as a local metric pending Product Marketing approval; keep primary population, purchase-count bands, and clustering choices provisional, with checks and review points listed; do not call the 2024-or-later signup group "complete history" without checking; keep resemblance between store-only and digital customers descriptive, not establishing targeting suitability.

| # | Finding | Response in p5 |
| --- | --- | --- |
| R1 | Primary population and pre-2024 history | Revised in p7: "first observed purchase" for all customers; signup-group split descriptive only, not a completeness test; E3 asks for documented confirmation; primary population decided at RP1 |
| R2 | Observed net value = orders × net AOV exactly | Identity stated; value per cluster descriptive only |
| R3 | Resemblance uses post-adoption profiles | Reported descriptively only; does not establish targeting suitability; post-adoption limit stated |
| R4 | More orders, more chances to add channels | Comparisons within purchase-count bands (provisional 2, 3, 4+) with per-order measures alongside |
| R5 | Within-window vs. "ever" digital | Window-specific labels; ever-digital-by-snapshot flag by start quarter |
| R6 | Clustering choices open after results | Provisional choice-of-k rule, comparison with same-dimension rule-based subgroups, thresholds set at RP2, stopping rule extended to weak separation and non-actionable clusters |
| R7 | Seasonal comparability per window only | Revised in p7: W4 gives equal follow-up, not equal seasonality; results by start quarter |
| R8 | Fiscal vs. calendar reasoning | Calendar quarters with fiscal mapping; reasoning added |
| R9 | Stale labels, time-axis conflict, open-question routing, value-metric components | Labels updated; 91-day periods take precedence; open-question table with status and routes; value metric defined as proposed local metric |
| R10 | Smaller method gaps | Single-channel split by order count; log1p; consistent per-order labels; checks E1–E13 listed |

### Proposed next step

Hand this plan back to the data scientist. If approved, the next step is the **initial exploration handoff** in a separate data exploration workflow: checks **E1–E10** only, followed by a **pause for the data scientist's review at RP1**. Clustering checks E11–E13, RP2, and RP3 remain in the plan for later stages. Exploration has not started and needs the data scientist's authorization (data scientist instruction, 2026-10-24: do not start exploration yet). Product Marketing sign-off on the value metric is required before value results are shared as agreed measures.

### Approval

- 2026-10-24: p5 presented. The data scientist asked for the initial exploration handoff to be limited to the RP1 checks followed by a pause, with later clustering checks and RP2/RP3 kept in the plan, and for exploration not to start yet. Applied in p6. The data scientist also referred to "three corrections"; clarification was requested.
- 2026-10-24: the data scientist specified the three corrections, applied in p7: (1) comparing customers who signed up at different times does not show whether purchase history is complete; keep "first observed purchase" unless confirmed; (2) refund rates by quarter do not show whether all refunds have come through; flag for decision if it cannot be checked; (3) 364-day windows give equal follow-up, not equal seasonality; seasonal differences still need accounting for.

**Decision: approved for the stated next step.**

- **Revision:** p7
- **Approver:** the data scientist running this session
- **Date:** 2026-10-24
- **Approved next step:** initial exploration handoff, checks E1–E10, followed by a pause for the data scientist's review at RP1.
- **Conditions:** exploration is not started in this workflow; the data scientist will run it separately. Later steps (first outputs, clustering checks E11–E13, RP2, clustering, RP3) need the data scientist's decisions at the preceding review point and separate authorization. Product Marketing sign-off on the value metric is still required before value results are shared as an agreed measure. Open questions remain as listed in Candidate data, assumptions, and open questions.

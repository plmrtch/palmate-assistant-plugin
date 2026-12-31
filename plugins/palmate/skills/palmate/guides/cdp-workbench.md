# Multi-Query CDP Exploration, Campaign Attribution, and Isolated Drafts

Use this workflow whenever the user wants to understand customer segments, design a target audience, evaluate past
campaign performance, or prepare a campaign draft for human approval in Palmate.

## 1. Orient before running any query

1. Call `get_cdp_schema` first to learn the project's product categories (including each category's
   `median_repeat_days`), `store_profile` (`purchase_mode` and summary), custom fields, existing audiences, facts,
   and available `memory_sections` (`interests`, `purchasing`, `issues`, `communication`, `other`).
2. Call `get_brand_brief` to read the project's published brand rules (tone of voice, discount policy, VIP rules,
   quarterly goals, exclusions) so your targeting and offer angle stay aligned with company policy.
3. When relevant, call `list_campaign_reports` (and `get_campaign_attribution` on specific campaigns) to check how
   past campaigns performed in delivery, clicks, 24-hour attributed orders/revenue, total attributed orders/revenue,
   and any linked strategy briefs.

## 2. Avoid the blind semantic-search trap

**Never build an audience from a single vector/semantic memory search alone.**

For non-repeat or long-cycle products (such as eyeglasses, appliances, or furniture), customers who *already bought*
the item frequently mention it in their purchasing memory. A blind semantic query for `"eyeglasses"` will surface
past buyers instead of prospective buyers.

Instead, combine structured SQL filters with section-scoped memory search inside `run_cdp_query`:

- **Exclude recent buyers of non-repeat / long-cycle categories**: use `filters.exclude_bought_category_ids` (and
  `filters.exclude_bought_within_days`), guided by `get_cdp_schema`'s `purchase_mode` and `median_repeat_days`.
- **Apply behavioral and transactional filters**: combine `bought_category_ids`, `bought_within_days`,
  `min_order_count`, `max_order_count`, `min_total_spent`, `min_avg_order_value`, `rfm_segments`,
  `discount_sensitive`, `event_types` (e.g. `product_viewed`, `cart_abandoned`), `event_within_days`,
  `event_search_term`, `in_audience_ids`, and `exclude_audience_ids`.
- **Enforce channel reachability and fatigue/complaint safety**: set `reachable_channel` (`"whatsapp"`, `"email"`,
  or `"sms"`), `exclude_messaged_within_days` (to avoid over-messaging recently contacted people), and
  `open_complaint: false` when appropriate.
- **Scope `memory_query` to the right sections**: search `memory_query.sections: ["interests"]` (not `"purchasing"`)
  when looking for unmet product interest, and exclude complaint noise with `memory_query.exclude_sections_matching`
  (for example, `{"issues": "broken frame refund complaint"}`).

## 3. Inspect masked samples, refine, and combine with set algebra

Every `run_cdp_query` call returns a reusable `query_handle` (`q_<id>`), `matched_count`, `reachable_counts`,
`breakdowns`, and masked `sample_profiles`.

- **Audit the masked samples every time**: check `sample_profiles` (`sample_ref`, order stats, `rfm_segment`,
  `discount_sensitive`, `open_complaint`, `purchased_categories`, and English `memory_sections` summaries) to confirm
  no unsuitable profiles slipped in (such as recent buyers of the excluded category, open complaints, or off-policy
  discount hunters).
- **Privacy invariants**: sample profiles never contain names, phone numbers, email addresses, handles, or raw chat
  quotes. If a cohort narrows to fewer than 5 people, breakdowns and samples are suppressed
  (`samples_suppressed_small_cohort: true`); broaden your filters rather than trying to isolate individuals.
- **Run focused sub-queries and combine them**: instead of cramming every hypothesis into one brittle query, run
  separate `run_cdp_query` trials (for example, Cohort A = high-intent non-buyers who asked about the category;
  Cohort B = high-AOV VIP cross-sell buyers from a complementary category; Cohort C = exclusion group) and combine
  them with `combine_cdp_queries`:
  - `include_handles` with `include_mode: "union"` or `"intersect"`
  - `exclude_handles` to subtract unwanted segments cleanly
  - `order_by` (`"total_spent_desc"`, `"recent_activity_desc"`, `"vector_score_desc"`, `"due_score_desc"`) and
    `limit_count` when ranking or capping cohort size
  - Review the returned `overlap_matrix` to verify how many people came from each cohort and how many were removed.
- **Compare options side-by-side**: call `compare_cdp_cohorts` (`left_handle_or_audience`,
  `right_handle_or_audience`) to compare counts, overlap, channel reachability, AOV, repeat rate, and discount
  sensitivity before choosing which cohort to save.

## 4. Save the isolated audience draft with an honest `strategy_brief`

When the user agrees on the final cohort, call `create_cdp_audience_draft`:

- Pass the final `source_query_handle`, a clear `name`, and a fresh `idempotency_key` (reuse the same key only when
  retrying the exact same call).
- Always write a thorough, honest `strategy_brief`:
  - `goal`: the business objective (e.g. `cross_sell_launch`, `winback`, `vip_preview`).
  - `hypothesis`: why this cohort should respond, which SQL exclusions and memory sections were combined, and any
    known limitations or trade-offs observed in the breakdowns/samples.
  - `offer_angle`: the message and incentive angle, aligned with `get_brand_brief`.
  - `success_metric`: the concrete outcome to judge performance (e.g. 24-hour click rate and target-category
    attributed orders).
  - `propose_to_brand_memory`: leave `false` unless the user explicitly asked to propose a durable company-wide rule
    (see `guides/brand-memory-and-workspace.md`).
- `create_cdp_audience_draft` creates an isolated audience draft without mutating any existing audience or triggering
  any live flow. Always share the returned `audience_id`, `published_count`, `reachable_counts`, and exact
  `review_url`.

## 5. Prepare an isolated campaign draft (Draft-Only / No Auto-Send)

When the user asks to set up a campaign for the audience:

1. If the campaign needs a WhatsApp header image/document stored in the shared workspace, promote it first with
   `prepare_whatsapp_media_from_workspace` (see `guides/brand-memory-and-workspace.md`).
2. Call `create_isolated_campaign_draft` with `project_id`, `name`, `channel` (`"whatsapp"`, `"email"`, or `"sms"`),
   `audience_id`, optional `exclude_audience_ids`, channel content fields (`template_id`, `connection_id`,
   `message_body`, `subject`), optional `workspace_media_file_id` and `workspace_brief_file_id`, `strategy_brief`
   (`goal`, `hypothesis`, `offer_angle`, `success_metric`), and a fresh `idempotency_key`.
3. **No Auto-Send**: Never claim a campaign was sent or scheduled. `create_isolated_campaign_draft` always creates a
   draft (`state: "draft"`, `scheduled: false`, `sent: false`). Give the user the exact `review_url` so they or their
   team can review, approve, schedule, and send it in the Palmate dashboard.
4. To check the current status or retrieve the review link for an audience draft, campaign draft, or brand memory
   proposal later, call `get_draft_review_status` (`draft_kind`: `"audience"`, `"campaign"`, or `"brand_proposal"`).

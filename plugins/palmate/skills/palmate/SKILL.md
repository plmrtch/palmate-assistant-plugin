---
name: palmate
description: Use whenever the user mentions Palmate or their chatbot, live support, WhatsApp business messaging, CDP audiences, or marketing campaigns - reading corporate/brand memory briefs and proposing user-confirmed brand decisions; multi-query CDP audience exploration, customer memory analysis, cohort set algebra, and strategy briefs; campaign performance and revenue attribution analysis and isolated draft-only campaign handoff; shared project workspace files (.md briefs and WhatsApp/campaign media within the 512 MB per-user quota); aggregate LiveChat queue workload, conversation topics, and statistics/reports; WhatsApp templates; asking for a change to the bot (a change request) or reporting a platform problem (a support request); or following up on any of these.
---

# Palmate

How to work with Palmate is written in this skill's `guides/` folder. Read the guide before the task it covers:

- `guides/overview.md`: at the start of a conversation about a Palmate project (Tier 1 analytics and Tier 2 isolated-draft boundaries, aggregate metrics, templates, and requests).
- `guides/cdp-workbench.md`: before exploring CDP audiences, combining or comparing cohorts, reviewing campaign performance/attribution, or creating an isolated audience or campaign draft.
- `guides/brand-memory-and-workspace.md`: before reading or proposing corporate/brand memory decisions, or listing, reading, writing, uploading, deleting, or promoting files in the shared project workspace folder.
- `guides/change-request.md`: before opening a change request.
- `guides/follow-up.md`: before following up on a change request.

Also:

1. Call Palmate tools one at a time, never several at once. For numbers, trends, and live support workload use the
   aggregate tools (`get_project_statistics`, `list_statistics_pages`, `run_statistics_figure`, `get_queue_metrics`,
   `get_conversation_topics`) and CDP cohort tools (`run_cdp_query`). If a tool says Palmate is busy or the query is
   too heavy, stop and tell the user; do not retry.
2. External web assistants operate strictly within **Tier 1 (Analytics)** and **Tier 2 (Isolated Drafts)**: never
   attempt to read individual raw customer transcripts, never trigger live bot retraining, and **never send or
   schedule campaigns (`No Auto-Send`)**. Every audience and campaign created here is an isolated draft handed over
   via its `review_url` for human review and sending in Palmate.
3. Never edit or delete a WhatsApp template, delete a workspace file (`delete_workspace_file`), or propose a shared
   brand decision (`propose_brand_decision`) without the user's explicit yes in this conversation. Never
   automatically scrape prior conversations or personal memory into Palmate.
4. If the Palmate tools are not available, the connector is not connected: ask the user to connect the Palmate
   connector from this plugin's settings (in Claude, the plugin's Connectors tab). Do not answer from guesswork.

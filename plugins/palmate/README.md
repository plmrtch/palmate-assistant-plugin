# Palmate for Claude

Use Palmate from Claude on the web, desktop and mobile. The plugin connects Claude to your Palmate account within
strict **Tier 1 (Analytics)** and **Tier 2 (Isolated Draft)** boundaries so it can read aggregate chatbot statistics,
topic trends, and live queue metrics; read your brand memory brief and propose user-confirmed brand decisions;
explore CDP audiences and campaign attribution; share markdown briefs and media in your project workspace (512 MB
per-user quota); prepare isolated audience and campaign drafts with Palmate review links; manage WhatsApp templates;
and open or follow change requests.

## Install

1. In claude.ai or the Claude desktop app, open **Customize > Plugins > Add > Add marketplace** and enter
   `plmrtch/palmate-assistant-plugin`. Turn on **Sync automatically** so new versions reach you without any action.
2. Install the **palmate** plugin.
3. On the plugin's **Connectors** tab, connect the Palmate connector and approve the connection on the Palmate page
   that opens (a second factor is required). No client ID is needed.

## What it contains

- The Palmate connector (`https://api.palmate.ai/api/palmate-mcp/mcp/`).
- One skill and two commands (`/change-request`, `/request-status`). The skill carries the guides Claude follows to
  work with Palmate: `overview`, `cdp-workbench`, `brand-memory-and-workspace`, `change-request`, and `follow-up`.

## What you can ask

- "How many conversations did the bot have last week, how many went to a live agent, and what were the top topics?"
- "Check our brand brief and CDP schema, then explore a target audience for our new launch while excluding recent
  buyers of that category and open complaints."
- "How did our recent campaigns perform in 24-hour attributed orders and revenue?"
- "Save this campaign brief as a markdown file in our shared workspace and prepare an isolated campaign draft for
  review in Palmate."
- "Create a WhatsApp template for our winter launch and tell me when Meta approves it."
- "Ask Palmate to make the bot answer shipping questions in a shorter way."
- "What is the status of the change request I opened yesterday?"

Claude asks for your explicit yes before irreversible or shared actions: editing or deleting a WhatsApp template,
deleting a workspace file, or proposing a shared brand decision.

## What it cannot do

- **No raw customer transcripts**: It never reads individual end-customer chat transcripts.
- **No Auto-Send**: It never sends or schedules campaigns, and never overwrites a live automation's active audience
  in-place; every audience and campaign is saved as an isolated draft for human approval and sending in the Palmate
  dashboard.
- **No live bot retraining or direct edits**: Bot retraining, campaign sending/scheduling, team management, reviews,
  and cancelling running work are done in the Palmate dashboard. Direct editing is done in Claude Code with the
  Palmate CLI (the separate `palmate-agent` plugin); this plugin's connector is for Claude on the web, desktop and
  mobile.

## Requirements

A Palmate account with an eligible project role. Projects are open to Claude and ChatGPT by default; Palmate support
can close one.

## Privacy and terms

Claude calls the connector with your own account and sees only the projects open to it; the plugin stores nothing
itself. See the [Palmate privacy policy](https://palmate.ai/privacy-policy) and the
[terms of use](https://palmate.ai/privacy-policy#terms-of-use).

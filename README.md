# Palmate for Claude and ChatGPT

The Palmate plugin marketplace for Claude on the web, desktop and mobile, and the same plugin for ChatGPT. It holds
one plugin, `palmate`, which connects Claude or ChatGPT to your Palmate account within strict **Tier 1 (Analytics)**
and **Tier 2 (Isolated Draft)** boundaries:

- Read aggregate chatbot statistics, conversation topic trends, and live support queue metrics (never raw individual
  customer transcripts).
- Read your project's published corporate/brand memory brief and propose user-confirmed brand decisions for review.
- Explore CDP audiences with multi-query filtering, section-scoped customer memory analysis, cohort set algebra, and
  saved strategy briefs, and review campaign revenue attribution.
- Share markdown briefs and campaign/WhatsApp media in your project's shared workspace folder (512 MB per-user quota).
- Prepare isolated audience and campaign drafts handed over to Palmate via a review link (**No Auto-Send**: external
  assistants never send or schedule campaigns directly).
- Manage WhatsApp templates and open or follow change and support requests.

## Add it to Claude

1. In claude.ai or the Claude desktop app, open **Customize > Plugins > Add > Add marketplace** and enter
   `plmrtch/palmate-assistant-plugin`. Turn on **Sync automatically** so new versions reach you without any action.
2. Install the **palmate** plugin.
3. On the plugin's **Connectors** tab, connect the Palmate connector and approve the connection on the Palmate page
   that opens (a second factor is required). No client ID is needed.

Access to each tool follows your Palmate project role. Projects are open to Claude and ChatGPT by default; Palmate
support can close one.

## Add it to ChatGPT

The ChatGPT plugin is packaged separately, because Claude's plugin directory accepts only the files Claude itself
reads in `plugins/palmate`. `chatgpt/palmate` holds what only ChatGPT reads: the manifest (`plugin.json`), the
connector (`mcp.json`) and the listing images (`assets/`). The skill is shared: build the ChatGPT ZIP with

    python3 scripts/build_chatgpt_zip.py

which copies `plugins/palmate/skills/` into it (the two commands are Claude-only and stay out).

1. Upload the ZIP as a personal plugin, or have a workspace admin publish it. Custom MCP servers need a paid
   plan: Business and Enterprise/Edu get every tool, Pro gets the read tools only (OpenAI's plan rules).
2. Connect the Palmate connector and approve the connection on the Palmate page that opens. No client ID is needed:
   ChatGPT identifies itself with its own client metadata document.

Keep the connector URL the same in `chatgpt/palmate/mcp.json` and `plugins/palmate/.mcp.json`. Put nothing in
`plugins/palmate` that Claude does not read (its directory refuses other files from an unverified organization).

## What it sends

Claude (or ChatGPT) calls the Palmate connector at `https://api.palmate.ai/api/palmate-mcp/mcp/` with your own
account: it reads aggregate project data and prepares isolated drafts or user-confirmed changes (audience and
campaign drafts, brand memory proposals, workspace files, WhatsApp templates, and change requests). The plugin stores
nothing itself. The workflow guides live inside `plugins/palmate/skills/palmate/guides/` and ship with each plugin
version.

For Claude Code and direct project editing, use the Palmate CLI plugin in `plmrtch/palmate-plugins` instead.

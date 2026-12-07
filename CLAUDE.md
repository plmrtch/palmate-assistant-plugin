# Working in this repository

This repository is the `palmate-assistant` marketplace. Claude's plugin directory and every install with automatic
sync read its `main` branch, so each commit that reaches `main` is scanned by the directory and shipped to customers.

## Never push to `main` directly

- Do the work on a branch (`git switch -c <short-name> origin/main`) and open a pull request into `main`.
- Push the branch or open the pull request only when the user asks for it.
- The user merges the pull request. Do not merge it, and do not push to `main`, unless the user explicitly asks for
  that push in this conversation. An ambiguous instruction ("don't push yet", "push when done") means: do not push,
  ask.
- No force-push and no revert on `main`: fix a bad release with a new version.

## What goes where

- `plugins/palmate` holds only the files Claude reads: `.claude-plugin/plugin.json`, `.claude-plugin/icon.png`,
  `.mcp.json`, `README.md`, `skills/` and `commands/`. The directory refuses any other file from an unverified
  organization, so ChatGPT files and repository notes (like this one) stay outside it.
- `chatgpt/palmate` is the ChatGPT package; `scripts/build_chatgpt_zip.py` builds its ZIP and copies the skills in.
- The skill must not tell Claude to fetch instructions at run time and follow them (the directory's security scan
  refuses it). The guides live in `plugins/palmate/skills/palmate/guides/`; they are a copy of the server's
  `repo/palmate_mcp/tools/customer/guides.py` (agent_backend). When that file changes, update the copies here and
  release a new version.

## Versions

- Claude: `plugins/palmate/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, always the same.
- ChatGPT: `chatgpt/palmate/plugin.json`, separate.
- Bump the version only when files the plugin ships change, and run `claude plugin validate plugins/palmate` and
  `claude plugin validate .` before the pull request.

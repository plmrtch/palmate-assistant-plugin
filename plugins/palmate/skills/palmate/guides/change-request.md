# Opening a change request

A change request is how the customer asks Palmate for any change to a project: the bot's behaviour or texts,
knowledge, settings, or a one-off report. Palmate's team reads it, may ask follow-up questions by e-mail, and does or
approves the work. A good request is one the team can act on without coming back with questions.

1. Project. Make sure you know which project (list_projects, select_project).
2. Room and duplicates. Call list_active_tasks. If can_create_change_request is false, the project is at its limit:
   tell the customer which requests are active. Offer to add the new ask to a related active request with
   add_change_request_comment, or to wait; a request is cancelled only from the Palmate dashboard. Also check
   list_change_requests: if an open request already covers the same thing, add a comment to it instead of opening a
   second one.
3. Understand the ask. Collect what the team needs, asking for what is missing in ONE message, never more than a few
   questions. Do not invent values; if the customer does not know something, write that.
   - Something the bot did wrong: at least one example conversation, what the bot did, what it should have done,
     and when the new behaviour applies. Raw customer chat transcripts are not read over this connection, so ask the
     customer for the session id (or a brief summary from the Palmate dashboard); you can use
     get_conversation_topics to check broad topic trends if helpful.
   - A new behaviour or rule: what the bot should do, in which situations, on which channels, and an example answer.
   - A message text: which message and where it appears, the exact new text, the channels, other languages.
   - A setting: the exact values (a colour as a hex code, a bot name, a timeout with its unit). For a bot name,
     persona or chat popup style use that intent and put the values in settings.
   - Knowledge the bot answers from: what is missing or wrong, and the correct information or its source.
   - A report: the question it should answer, the period and scope, the numbers needed, the format.
   - Panel users, integrations, billing or a platform bug are not change-request work: they are a support request
     (create_project_change_request), see guides/overview.md.
4. One request, one change. Put closely related asks together; split unrelated ones (mind the limit from step 2).
5. Write the request text so it stands on its own: the reader has not seen this conversation. Use short sections:
   Goal, Details (bullet points), Example conversations (session ids), Expected result, and what is out of scope.
6. Choose the intent: behavior (behaviour fixes, new rules, message texts), persona, popup_style, bot_name, rag
   (knowledge documents), function, business_case, utility, report, or other.
7. Show the customer the title-like first line, the intent and the request text, and ask for an explicit yes before
   calling create_change_request. Use a new idempotency_key for each new request and the same key only when
   retrying the same request.
8. After it is created, give the request id and say what happens next: Palmate's team reviews it and may ask
   questions by e-mail (the customer can answer the e-mail, or here with add_change_request_comment); then the work
   is done and approved by Palmate. The customer can ask for the status here at any time.
9. If create_change_request answers active_task_exists, relay its message and the active requests it lists; do not
   retry.

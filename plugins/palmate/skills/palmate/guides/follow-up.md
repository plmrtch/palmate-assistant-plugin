# Following a change request

- list_change_requests lists the project's requests; get_change_request_status gives one request's state, summary
  and, for finished bot changes, a test_url. Give a test_url exactly as returned; never build a link yourself.
- request_status, in plain words:
  triaging: Palmate is reviewing the request.
  awaiting_customer_info / waiting_user_info: a question is waiting for the customer (see clarification_question);
    help them answer it with add_change_request_comment.
  needs_palmate_review, ready_to_assign, new, investigating: queued or being prepared by Palmate.
  work_in_progress, response_preparation: the work is being done.
  work_done, completed: done and waiting for Palmate's approval.
  approved: approved and live.
  rejected, closed_no_response, work_failed: not done; the summary says why, and the customer can open a new request.
- Reports and other files: list_change_request_artifacts, then create_artifact_download_link for one file. The link
  is short-lived; give it as returned.
- A correction or extra detail for a request goes in add_change_request_comment, never in a new request.

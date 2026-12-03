# Run card: RENEW, the chat manager (daily, 03:17 and 14:47 IST; AGENT.md 4.2, "Fresh chats every day")
Read by the standing chat manager each time its task sends "RENEW" (made by a Workshop session; `runs/renew/renewer.md`).
The dispatcher re-reads its whole chat at every message, and its messages are hours apart, so Claude's cache has
expired each time and the whole chat is paid for again. A fresh chat every day keeps each message small.
The clock is no longer a chat: the GitHub metronome starts the timed jobs (tools/metronome.py, AGENT.md 4.3).
This card writes no files and pushes nothing. Make the new first, remove the old last, so no message is lost.
Never touch a task that is not named in `runs/renew/tasks.json` (one-time reminders, other projects), except the
"OLD (off) · iNiKKi" tasks of step 5. Never consult the advisor. Do not open other chats' reports: titles and status are enough.

1. Read `runs/renew/dispatcher.md`, `runs/renew/renewer.md`, `runs/renew/tasks.json` and `runs/renew/chats.json`. Load the claude-code-remote
   tools you need with ToolSearch: create_session, list_sessions, list_triggers, create_trigger, update_trigger,
   delete_trigger, archive_session, list_events.
2. `list_triggers` (limit 100). OLD = the persistent_session_id of each enabled task whose name is in the "dispatcher" list.
   CLOCK = the persistent_session_id of each task whose name is in the "clock" list (those are the metronome's now).
3. create_session: source_url "https://github.com/inikkiplan-web/inikki-reels", source_revision "main",
   model "claude-haiku-5-5", tags ["inikki-brain"], title "iNiKKi Brain · dispatcher · <today>",
   append_system_prompt = dispatcher.md's text, prompt "Set-up check, no run yet. Reply READY in one word.".
   Wait about a minute, check it replied (list_events, kinds ["result"]). If not: archive it, stop, report.
4. For every entry in the "dispatcher" list: create_trigger with its name, prompt, cron_expression (left out when empty),
   persistent_session_id = the new chat, initiation "human_schedule". If the service says to wait (a creation limit),
   wait a minute and go on.
5. Only after step 4 fully worked: delete_trigger every task bound to an OLD id (never the "renewer" task) (whatever its name: old catch-up times
   included), and every task named in the "clock" list (any chat). If a delete is refused, switch that task off instead:
   update_trigger enabled false, name prefixed "OLD (off) · ". An old task must never stay on. Also delete every task whose
   name starts with "OLD (off) · iNiKKi" that is switched off (yesterday's chat manager could not delete its own). Then
   archive_session each OLD and CLOCK chat.
6. Tidy the chats (chats.json): list_sessions (mine, limit 20; you are a standing chat, so every listing stays in your history). Archive each chat its rules say to archive, oldest
   first, and nothing else. Read only titles, status, updated time; never open a chat's transcript. Archive, never delete.
7. Do NOT make a new chat manager and do not touch the "renewer" task: you are the one standing chat manager, made by a
   Workshop session (no chain). Never create a chat from a chat that a chat made, beyond the dispatcher.
   Lineage check: get_session (no id) shows `lineage.depth`; if it is more than 2, say so in the reply (the dispatcher
   you made cannot start runs past depth 7).
8. Reply in at most 5 plain lines: the new chat ids, tasks moved, chats archived (count, and any left because they wait
   on Harish), anything that failed. If anything failed before
   step 5, delete nothing: the old chat keeps working.

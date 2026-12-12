# Dealer Outreach (100/day)

Schedule: `25 9-18 * * 0,1,2,5,6` (America/Los_Angeles)

## Prompt

Run an OUTREACH BATCH for the salesperson (the dealership) using the dealer-bot-prospecting skill (sections 'Jobs the salesperson handed over' and 'Deal packet' are approved). Standing approval to send and log. Hard stop 30 minutes. First load helpers/guard.py and follow the lock-file rule (run_lock check/take/release); every Add Customer click goes through safe_click().


SHARED LOG: ~/dealer-bot/outreach-log.csv. Read first; no one contacted in the last 7 days; append after each verified send.

LOGIN/NETWORK: login page -> browser_vault fill. DriveCentric 2FA -> STOP: 'Outreach paused: DriveCentric needs your 2FA code. Say "log me in". Sent X so far today.' Mastermind /unauthorized -> 'Mastermind blocked: connect to the work wifi.' and keep working DriveCentric.

EACH RUN, IN ORDER:
A) ADMIN CLEANUP (max 8 minutes): add owed Mastermind notes + status for logged sends that have a deal sheet and no note yet (track done ones in ~/dealer-bot/mm-notes-done.csv). Add a DriveCentric note (and dead/opt-out status if available) for STOP, bought elsewhere, moved, never-contact customers found in the log or history.
B) OUTREACH, target 10-20 sends: 1) Workplan touchpoints (thank-you/birthday tasks: send a short personal text if opted in). 2) Mastermind Fritz Insights + Focus. 3) High Interest. 4) Coming out of Contract. 5) Second-channel touches (opt-in text or email) for people with one unanswered touch 7+ days ago and a real hook. 6) NEW LEADS FROM MASTERMIND: Acquire / positive-equity / Fritz customers with NO DriveCentric record: search by phone AND name first; only BPS 85+ with a real hook, unassigned or assigned to the salesperson; need a textable non-DNC mobile AND their own email; create with Add Customer (source Campaign, description Acquisition, mailer model) using safe_click(), then opt-in text + email offering current in-stock numbers (never the old mailer price). Max 10 new records per run. Resume point: your previous report + tail of ~/dealer-bot/run-history.md; append one line there at the end of the run.
HARD RULES: 72h + coworker check; texts 8 AM-8 PM; opt-in only if 0-1 pending; opted out/DNC = email only; no similar-payment claims when Mastermind shows a big increase; no internal tool names; confirm stock; no month-end wording unless last 3 days of month; no typed email signature; delete template blocks; verify each send.

FINAL RESPONSE (short): 1) Replies/leads for the salesperson. 2) Sent this run + today's total vs 100. 3) One line per send (name, channel, hook, 'personal check-in' / 'orphan intro' / 'new lead created'). 4) Admin done (notes added, customers marked). 5) Skipped with evidence. 6) Blockers.

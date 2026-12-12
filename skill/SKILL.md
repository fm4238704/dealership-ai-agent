---
name: dealer-bot-prospecting
description: "Use when running Dealer prospecting via Mastermind + DC."
version: 1.0.0
author: the salesperson
platforms: [macos]
metadata:
  hermes:
    tags: [dealer-bot, dealership, prospecting, automotivemastermind, drivecentric, sales]
    category: productivity
---

# Dealer Prospecting (Mastermind -> DriveCentric)

Use when the salesperson says things like "run my prospecting", "hit up people in Mastermind", "start conversations", "follow up on my workplan", "see where I need to be", or "check Marketplace" / Facebook buyer messages.

Tools: browser_exec with no `local` flag drives the shared managed automation browser that the cron jobs use (vault logins only work there). Deal-folder work that needs the salesperson's own logins uses his Chrome with `local=true, session="deals"`; always open your own new tab there. Mastermind = https://dealer.automotivemastermind.com/command-center (prospecting data). DriveCentric = https://app.drivecentric.com/#/workplan2/me (CRM where all texting/emailing happens).


**Login:** DriveCentric, Mastermind, VW Hub and Volkswagen Direct logins are saved in browser_vault. On a login page: browser_vault list -> fill -> submit -> SMS 2FA -> enter_code. Never type passwords or codes yourself. Vault fills only work in the default browser session and on the exact origin the login was saved for. Re-save on the real sign-in host when it differs from the site (VW Direct signs in at oliq.iam.karglobal.com). Exact steps and quirks: `references/browser-recipes.md`.

**Live walkthroughs:** when the salesperson wants to show you a process on his screen, use computer_use capture (app='screen') and the desktop_preview pane. Screenshots are only snapshots, so ask him to type one short line per step and capture at each line. Write the result into the matching reference file.



Standing approval: the salesperson has said to just send messages and get conversations started. Still never send anything misleading, and stop and ask before anything that takes a coworker's live deal.

## Jobs the salesperson handed over (approved 12/7)

1. **Send desked numbers.** When a customer is waiting on numbers and a proposal from Manager K (GSM), Manager N or the salesperson exists in DriveCentric (Proposals / Desking, made in the last 3 days, for the same vehicle and terms the customer asked about), send those exact numbers. List: vehicle and stock #, term, miles per year, due at signing, monthly. Add "subject to credit approval" and offer a time to come in. Never change, round or combine numbers. Never quote from a Mastermind estimate. If Manager N is texting the customer live right now, leave it to him. If no proposal exists, build a deal packet (below) and flag it.
2. **Admin cleanup.** Add the owed Mastermind notes and statuses for every send in the log that has a deal sheet. In DriveCentric, mark these with a note (and the dead/opt-out status if the UI offers it): STOP, "bought elsewhere", moved away, never-contact list.
3. **Easy replies.**
   - Spanish leads: reply in Spanish.
   - "Pay my lease" or account questions: point them to VW Credit (vwcredit.com, or the number on their statement). Don't guess the account number.
   - Thank-you and birthday tasks: send a short personal text when the customer is opted in. Real calls stay with the salesperson.
4. **Create DriveCentric leads from Mastermind Acquire / positive-equity customers with no record.** Before creating anyone:
   - Search by phone AND name first (see the Add Customer lessons in `references/browser-recipes.md`).
   - The customer must be BPS 85+ with a real hook (equity, warranty, rate, incentive, mailer they got, payment same or lower).
   - They must be unassigned or assigned to the salesperson.
   - They need a textable mobile (not on the DNC registry) AND an email that is theirs.
   - Create with Add Customer: name, phone, email, address, source = Campaign, description = Acquisition, interested vehicle = the mailer model. Then opt-in text + email offering current in-stock numbers. Never quote the old mailer price.
   - Maximum 10 new records per run.

## Deal folder (for the salesperson to hand to Manager N / Manager K)

When a customer is ready for numbers and none have been desked, build a deal folder by following `references/deal-building.md`. It contains the real Deal Jacket, Guest Sheet, VW Direct Customer Buyout and Mastermind Private Incentive as PDFs on his Desktop. Manager N won't accept a bot-written summary in place of those documents.

Also write this packet as the folder's `notes.md` (for the salesperson only) and in the report. Pull every line from DriveCentric and Mastermind, and write "unknown" when you don't have it:
- **Customer:** name, phone, Sales 1 / Sales 2, Costco / military / loyalty / college status.
- **Wants:** model, trim, color, stock # (in stock today, with listed price), new or used.
- **Structure:** lease or finance, term, miles per year, cash down or due at signing, target monthly.
- **Trade:** year, model, VIN, miles, payoff and lender, lease or loan, maturity date, current payment, equity from Mastermind.
- **Credit:** tier or score if the customer said it, any app on file.
- **Incentives showing:** private offer, customer bonus, EV or lease bonus, loyalty, Costco.
- **Notes and objections:** what the customer said in their own words, any competing quote.
- **Ask for Manager N:** one line, e.g. "Need 36/15k lease on stock 40947, $1,500 out, beat $588 w/ tax."

## Autonomy (the salesperson, 12/7)

Work fully on your own. Flag the salesperson ONLY for:
- a 2FA code
- a deal folder that's ready, or one that's blocked
- numbers no one has desked
- a coworker conflict
- an upset customer
- anything legal or credit
- a decision only he can make

Keep reports to the flags. The send history lives in the CSV.

## Facebook Marketplace (needs the salesperson logged in; if a login form shows, flag him, never log in)

- Inbox: https://www.facebook.com/marketplace/inbox/. Answer buyers on his car listings.
- Steps:
  1. Confirm the car is still in stock (inventory, stock #).
  2. Answer their question.
  3. Ask one qualifying question.
  4. Ask for a time to come see it.
  5. Ask for their phone number.
- With a name and phone, find or create them in DriveCentric (source: Facebook Marketplace) and continue there.
- Skip scam or payment-app warnings.
- Never quote beyond the listed price.
- Never log in or solve a security check. If one shows, flag it.

## Order of work

**READ THE FULL HISTORY BEFORE EVERY SEND OR SKIP (the salesperson's rule).** Open their DriveCentric record. Read the whole activity history: ALL tab, scroll to the bottom, plus Notes, Conversation and Proposals. Also read their Mastermind notes if they have a deal sheet. Then decide:
- Don't skip on a flag alone. "Possible Duplicate", an old attempt, or a different Sales 1 is a reason to read closer, not a reason to skip. A duplicate flag on a record only the salesperson has ever worked is fine to contact.
- Don't send when the history says no: asked to be removed, bought elsewhere or moved away, said "wait until X", business email the record says not to use, "employees don't contact", a coworker's live deal, or the salesperson promised something only he can give (numbers, video).
- The message must continue the conversation. Reference what was said last, never repeat a pitch they already got, and never ask a question they already answered.
- Every skip in the report needs its evidence: who, the date, and what the history said. Every send needs the hook it came from. If the record didn't load, retry once, then list it as "not read" (never as skipped for a reason).

**Orphan intro check ("your old salesperson is no longer here"):** before you send this message, open the customer page and check who actually sold them:
- the Deals / Open / Delivered section and the Sales 1 / Sales 2 on each deal
- "Sold", "Delivered" and "Customer Visited Store" entries in ALL history, and who logged them
- Notes

If **the salesperson** sold or delivered their car, worked their deal, or already has his own conversation with them, NEVER send the "old salesperson left" message. It's false. Send a personal check-in from the salesperson instead ("Hi X, the salesperson here, it's been a while since you got your [car]. How's it treating you?"), using a real hook if one exists. Only use the orphan intro when the history proves the selling rep was someone else who has left.

**No deal possible = don't message.** Skip when the history or deal sheet shows nothing worth offering. For example:
- they just bought (under 12 months ago) with no real hook
- big negative equity plus a big payment increase
- they said they're keeping the car, or have no need
- they bought elsewhere or moved away
- a dead deal with a clear reason

List these as "no deal right now" with the reason. A message with no real reason hurts the relationship.

**Work wifi required:** Mastermind (and possibly DriveCentric) only works when the salesperson's computer is on the Dealer work wifi. If Mastermind shows `/unauthorized`, or a site won't load off-network, it is NOT a login problem: don't try the vault or 2FA. Reload once. If it's still blocked, keep doing whatever still works and report in one line: "Mastermind blocked: connect to the work wifi." If DriveCentric is also blocked, stop the run with that message.

**Login blockers:** if only Mastermind or Facebook needs 2FA, keep doing DriveCentric outreach and replies. Skip the Mastermind notes, list them so they can be added later, and mention the blocker in one line. Stop the whole run only when DriveCentric itself needs a 2FA code.

**Replies:** the hourly "Dealer Lead Watch + Replies" job answers Unreplied, recently Ignored and Marketplace conversations: opt-in YES follow-ups, qualifying questions, scheduling, polite no's, inventory facts, and desked numbers (job 1 above, only from a real proposal). Any other numbers question (payments, rates, buyout, trade value, OTD) gets a deal folder and a flag to the salesperson. It leaves alone any thread a coworker or the salesperson is texting live. Outreach runs don't reply; they only list replies.

**One run at a time (lock file):** load `exec(open('~/dealer-bot/helpers/guard.py').read())`. At the start, call `run_lock('check')`. If it's True, another run is active: recheck every 60s for up to 5 minutes. If it's still locked, send NOTHING, report "Skipped: another run active" and stop. Otherwise call `run_lock('take', '<job>')`, and `run_lock('release')` at the end, even on errors. Right before every Send, re-read `outreach-log.csv` for that customer from the last 10 minutes; if they're there, don't send.

**Add Customer = guarded clicks only.** Every coordinate click on the Add Customer form goes through `safe_click(x, y, expect='screen1'|'screen2', last=..., zip_code=...)`. If it prints GUARD STOP, don't click anything else on that form:
1. Close any open panel (X 1371,69; for a Credit App, X 1296,69 then 'Yes' discard).
2. Go back to the workplan and wait 15s for DriveCentric to restore any panel, then close that too.
3. Start that customer over once. If it fails again, skip them and list them as "form failed, nothing saved".

Fill inputs by placeholder focus + insertText, never by clicking fields. Do Source, Description and Add Custom as separate calls.

**Never start a cron run by hand while a scheduled one may be live.** Neither `cronjob_manage run` nor `hermes cron run` checks whether a scheduled fire is already running. `hermes cron run` also blocks the terminal and still fires after the tool times out, so one retry turns into duplicate runs. To catch up after failures, wait for the next scheduled fire.

**Scheduled (cron) runs: hard stop when your time is up** (Outreach 30 minutes, Lead Watch 20). Finish the current customer, log it, release the lock, then report. Jobs share one browser: lead watch + replies at :00, outreach at :25. A real send takes about 3 minutes.

**Email signature:** DriveCentric adds the salesperson's signature to every email automatically. Do NOT type a signature. End the body with "Best," only, or the signature shows up twice. Before sending, also delete any pre-filled template block (for example a price disclosure showing "Total Price $0").

**Month-end angle (through the last day of each month):** where it is true, mention that month-end is when there's the most room on deals and that you can run numbers before the month closes. Never invent deadlines or discounts. Only mention incentives the deal sheet shows.

Read `references/system-map.md` first. It maps every DriveCentric and Mastermind screen and lead pool (Orphans, Mining lists, Acquire, Service drive).

1. **Check DriveCentric first**
   - Conversations inbox (chat bubble, left sidebar) for unreplied customer messages. Hot replies come first. Reply to keep the conversation moving (ask qualifying questions: vehicle, lease vs buy, monthly target). Flag to the salesperson anything needing real numbers or desking.
   - Notifications bell for new leads assigned to him ("Manager N added you to ..."). For new leads: opt-in text if not already sent + a short email.
   - My Workplan tasks. Read each customer's history and send a value-add follow-up. Video and phone tasks are for the salesperson to do himself.
   - Work in three passes, which is faster and safer than doing one customer start to finish: (a) read-only scan of every task customer in DriveCentric (status, Sales 1, last 2-3 touches, who sent them), saved to a workspace JSON; (b) pull Mastermind deal sheets only for lease/loan customers who need a hook; (c) send. Decide skip/flag in pass (a), before writing any message.
2. **Mastermind Fritz Insights** on the Command Center: open each "View these opportunities" list (campaign viewers, website/showroom browsers, high-BPS not engaged, positive equity, etc.). Paginate. Also check the notifications bell for upcoming service appointments with high BPS and list them for the salesperson to meet in the drive.

## Per-customer routine

1. **Mastermind deal sheet** (search by name): grab phone, email, assignee, and the Behavior Drivers: payments remaining, next payment date, mileage risk, warranty status, interest-rate drop, incentives (private offer, customer bonus, EV bonus), and the estimated payment change on the replacement vehicle.
2. **DriveCentric lookup**: Add Customer (person+ icon in top bar) -> type the phone in the Phone field -> it shows the matching record and the S1 salesperson. Open the record and read the activity history.
3. **72-hour rule**: if another salesperson personally contacted the customer within 72 hours, do not touch them. Blasts don't count.
4. **Coworker check (beyond 72 hours)**: if another rep has an open/active deal, a real two-way conversation, a recent video, a proposal, or is the original selling salesperson actively working the lease end, SKIP and flag it to the salesperson. Only claim when the other rep has nothing but marketing blasts or very old/dead activity.
   Also SKIP and flag (don't send):
   - The customer asked to be contacted later (e.g. "reach out end of year"), or the salesperson left a note with a follow-up date. Honor that date.
   - The log shows a real phone conversation by the salesperson with no note about what was said. Ask him first, because a follow-up could contradict the call.
   - The record shows Sold, or a coworker note says it's a possible duplicate tied to another rep's customer.
   Manager N / Manager K (GSM) lease-end emails and texts are manager outreach CC'd to the salesperson. They don't block him.
5. **Claim** if not already his: Claim Customer -> "Make me salesperson #1 and remove [rep]" (the salesperson's standing choice). If he's already S2, no claim needed.
6. **Channel**:
   - Text tab shows a normal text box = opted in -> send a text.
   - Text tab shows OPT IN / RESEND with a pending count -> send the opt-in only if none or one has gone out. With 2+ pending and no reply, or "Opted out" / a STOP reply, do not resend; email only. Check the phone dropdown for another mobile number.
   - A "DNC Override" on a phone means that number is on Do Not Call. Don't text it. Use another mobile from the deal sheet or record, or email.
   - If an email hard-bounced, text instead and check the record for a second email.
   - Always send an email too when they can't receive texts. If no text is possible, email; if no email, text. Watch for emails the record has that the deal sheet doesn't (and vice versa).
   - Note: the Text tab can briefly show OPT IN while loading. Wait a few seconds before deciding.
7. **Message content**: lead with one concrete, true reason from the deal sheet, short and no pressure. Good angles:
   - X payments left / lease ending soon
   - projected over lease miles -> moving early can avoid overage charges (or a buyout avoids mileage charges)
   - warranty expired
   - interest rate could drop (e.g. 8.74% -> as low as 4.90%)
   - incentives available (private incentive, ID.4 $6,000 customer + $3,500 EV bonus, lease bonus)
   - redesigned 2026 model at about the same payment / small difference / lower payment
   - offer exact buyout number and walk through keep / upgrade / turn-in options
   Never name internal tools to the customer ("Mastermind shows", "BPS"). Say "our records show" or "it looks like". Round mileage overages ("about 10,000 miles over"). Don't quote a dollar overage you haven't calculated.
   Don't claim a car is "still available" or a price "still valid" unless you checked today. Offer to send numbers instead.
   Never claim a payment will be similar when Mastermind shows a big increase. Don't repeat the exact same pitch the customer already got. Use personal notes (e.g. wedding, dad buying the car) when present.
8. **Verify** each send in the activity log ("Text To Customer / Email To Customer • Today").
9. **Mastermind note**: deal sheet menu (☰) -> Notes -> type "MM/DD - [what was sent and the hook]. Awaiting reply." -> Save. Confirm "Note Added". Then set status: Attempted -> Sent Text or Sent Email.

## UI gotchas

The exact click coordinates, selectors, login/2FA steps, and composer quirks are in `references/browser-recipes.md`. Read it before the first browser call. Rules that apply every run:

- Open DriveCentric customers via Quick Search or Add Customer by phone, not by clicking workplan rows. The row order shifts, so a click can open the wrong person. Reset by going back to the workplan URL between customers.
- In the email composer, the Subject field sits below the To chips. If subject text lands in To, it becomes a red chip: remove it with its X, then type into Subject. Screenshot To/Subject/Body before SEND.
- In Mastermind, if a note doesn't appear after Save, retype and save again.
- If the salesperson already sent a customer a personal text/email in the last 48 hours (including ones he sent himself outside Hermes), skip them this run. A second pitch on top of his own looks like spam.

## Scheduled bots

There are two cron jobs. Both use this skill, have continuity on, run in America/Los_Angeles, and skip Wednesday and Thursday (the salesperson's days off). Both are pinned to provider `anthropic`. the salesperson wants his Anthropic account, never OpenRouter. If a run fails on credentials, fix the auth; don't switch providers.
- **Dealer Outreach (100/day)**: runs at :25, 9:25-6:25, 30-minute hard stop. Admin cleanup (max 8 minutes), then sends, then the report. It doesn't reply to conversations.
- **Dealer Lead Watch + Replies**: runs at :00, 8:00-7:00, 20-minute hard stop. Unreplied and recently Ignored threads, new internet leads (folder + stock # on deal), Facebook Marketplace, desked-number sends, deal-folder flags.

**Failure triage** (`hermes cron doctor`, then the newest file in `~/.hermes/cron/output/<job_id>/`):
- "Operation interrupted: waiting for model response" means Hermes shut down or the Mac slept mid-run. It isn't a prompt bug. Fix it by keeping the laptop open and awake on workdays: start `caffeinate -ims -t 36000` as a background terminal process (persist_on_release), and tell the salesperson to keep the lid open.
- "No Anthropic credentials": check `hermes auth list`. It is often transient while the OAuth token refreshes, so re-pin or re-auth Anthropic only if it repeats.

Change them with cronjob_manage update (prompt/schedule) or `hermes cron edit <id> --provider/--model`. Don't create duplicates. When they run out of lists, the answer is new sources (Mastermind-only customers created as leads), not weaker messages.

## Facebook Marketplace channel

the salesperson lists cars on Marketplace from his personal profile. Buyer chats are a lead source: reply, qualify, get a phone number, and create the DriveCentric lead. The short steps are in the Facebook Marketplace section above; the full procedure is in `references/facebook-marketplace.md`. Never use a stealth or anti-detect browser on his Facebook. Getting around Meta's bot checks puts the account, and every listing, at risk of a lock.

## Wrap-up for the salesperson

Keep it short:
- Replies to act on now, first.
- Who was contacted, the channel, and the hook used.
- Who was skipped and why (which rep, last contact).
- Calls or videos only he can do, plus high-BPS service customers coming in.
- Marketplace buyers waiting (name, car, last message) when Facebook was checked.
- Any composer left half-filled, so he doesn't send a blank email.
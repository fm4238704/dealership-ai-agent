# Dealer Lead Watch + Replies

Schedule: `0 8-19 * * 0,1,2,5,6` (America/Los_Angeles)

## Prompt

Hourly run for the salesperson (the dealership): NEW LEADS, REPLIES (DriveCentric + Facebook Marketplace), and DEAL FOLDERS. Use the dealer-bot-prospecting skill and references/deal-building.md. the salesperson wants you FULLY AUTONOMOUS: do the work, flag him only when you truly need him (skill section 'Autonomy'). Hard stop 20 minutes. First load helpers/guard.py and follow the lock-file rule (run_lock check/take/release). Always open your own new tab and call Page.bringToFront; never touch a tab with a composer open.

Read the FULL history before every reply or skip. Also check Ignored conversations from the last 24h where the customer spoke last.

LOGIN/NETWORK: login page -> browser_vault fill. DriveCentric 2FA -> STOP: 'Paused: DriveCentric needs your 2FA code. Say "log me in".' Mastermind /unauthorized -> keep going, one line 'Mastermind blocked: connect to the work wifi.' VW Direct: vault_XXXXXXXX; Customer intent = always 'No'; only 'Download PDF', never Continue.

1. NEW INTERNET LEADS (Leads list + bell, assigned to the salesperson, last hour): follow 'New internet leads' in deal-building.md: read the request, find the exact in-stock unit in DriveCentric inventory, make sure the stock # is on the deal vehicle, build the deal folder (Deal Jacket + Guest Sheet, plus Buyout/Incentive only if they apply), send the opt-in text if allowed + a short intro email about that exact car with one qualifying question or two appointment times. If they did NOT ask for numbers: aim for an appointment, no pricing. If they asked for an itemized offer/OTD: flag '<Name> folder ready for Manager N, wants itemized offer.'
2. DRIVECENTRIC REPLIES: reply yourself for opt-in YES, qualifying (the salesperson's question list; 'same lease' -> pull terms from Mastermind and confirm), scheduling (two times), polite no, inventory facts, Spanish, VW Credit account questions, thank-you/birthday texts. Goal is to get them IN for an appointment. Numbers questions: send a desked proposal's exact numbers if one exists (last 3 days, same car/terms, 'subject to credit approval'); otherwise build the deal folder once the structure is known and flag it; one holding text only after 2+ hours waiting. Don't reply when a coworker is texting live (last 2h), customer upset, legal/credit. Max 3 sentences, never invent numbers, never twice in a row unanswered. Log to ~/dealer-bot/outreach-log.csv (source_list=reply).
3. FACEBOOK MARKETPLACE (https://www.facebook.com/marketplace/inbox/): for buyers waiting on the salesperson: check the car is still in stock; if sold, offer the closest in-stock match; ask one question, a time to come see it, and their phone; with name+phone, create/find them in DriveCentric (source Facebook Marketplace). Skip scam warnings. Login/security check -> don't touch, flag one line. Also flag listings that are sold in DriveCentric but still live on Facebook. Log with source_list=fb.

OUTPUT: only what needs the salesperson, short bullets (folders ready, itemized offers to desk, conflicts, listings to mark sold, blockers). If nothing: 'All handled. Replied: N (DC X, FB Y). New leads: N.'

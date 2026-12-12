# Facebook Marketplace buyer chats

## Which access path works
- **Composio (CLI `~/.local/bin/composio`)**: the salesperson's Facebook connection is active, but Composio's Facebook tools (FACEBOOK_GET_PAGE_CONVERSATIONS, FACEBOOK_SEND_MESSAGE) only reach **Pages**. Marketplace chats on a personal profile can't be reached this way. Run `composio execute FACEBOOK_LIST_MANAGED_PAGES -d '{}'` first. An empty list means Composio can't help with Marketplace. If he later lists from a Page, switch to Composio: it uses Facebook's official, safe path.
- **Hosted connectors / manage_connections**: Facebook isn't offered there.
- **Browser login (what works)**: the Facebook login is saved in browser_vault (origin https://www.facebook.com). Log in through the **Desktop preview pane**, not the managed browser_exec browser:
  1. `desktop_preview open https://www.facebook.com/login`
  2. `browser_vault fill` with `target: "preview"`
  3. the salesperson clicks Log in, solves any robot check, and approves 2FA on his phone. He can see the preview pane but not the managed browser, and the managed browser gets a robot check right away.
  4. Confirm with `desktop_preview read` (the feed shows "What's on your mind, Nando?").
- Do not use stealth/anti-detect browsers (e.g. Obscura `--stealth`) to get around Meta's checks. That's account-lock risk and it doesn't solve the robot check anyway. Obscura (non-stealth, `~/.local/bin/obscura`) is fine for general scraping elsewhere.

## Reading the inbox
- `desktop_preview open https://www.facebook.com/marketplace/inbox`, then `desktop_preview read`. The text lists each thread as `Name · <listing title>`, the last message, and the date. "X is waiting for your response" and Unread mark the hot ones. Threads that only show "Beware of common scams..." have no real buyer message.
- One buyer name can show up on several listings (the same person asking about 2-3 cars). Check before replying so you send one combined message instead of three.
- Background cron runs may not be able to reach the preview pane. If so, Facebook work happens only when the salesperson is in the app and asks ("check Marketplace").

## Reply procedure (send flow not yet validated end to end; read/screenshot before every send)
1. Reply only to buyers who messaged first. No cold messages, and go slow, so Meta doesn't flag the account.
2. Before saying a car is available, check the stock in DriveCentric/inventory today. Listings go stale when cars sell.
3. Qualify in one short message: still interested in this car, cash or finance, trade-in, and best phone number to set a time.
4. When they give a phone number: DriveCentric Add Customer with name + phone. Note the Marketplace listing they asked about and the source "Facebook Marketplace". Then follow the normal channel rules (opt-in text, etc.).
5. List every Marketplace buyer in the wrap-up: who replied, the car, the next step.

# Building a deal folder for Manager N / Manager K

Use when a customer is ready for numbers and no one has desked a proposal yet. Goal: a printed folder the salesperson walks to the desk. The bot gathers documents. It never desks or quotes numbers itself, and never sends payments to the customer until a desk proposal exists and the salesperson says go.

## Required hand-off format (non-negotiable)

Manager N only accepts the REAL dealership documents. A bot-written summary can't be handed over. One folder per customer, on the salesperson's Desktop:

`~/Desktop/Dealer Deals/<First Last>/` (`~/dealer-bot/deals` symlinks here)

| File | Source |
|---|---|
| `1 Deal Jacket.pdf` | DriveCentric, customer, Actions, Documents, "Deal Jacket Cover Sheet" |
| `2 Guest Sheet.pdf` | DriveCentric, same Documents dialog, "Guest Sheet" (notes written on the back) |
| `3 Customer Buyout.pdf` | Volkswagen Direct, Payoff Quote and Turn-In |
| `4 Private Incentive.pdf` | Mastermind, Private Incentive Lookup (the ONLY thing taken from Mastermind) |
| `notes.md` | bot's packet for the salesperson only, not handed over |

If any of 1-4 is missing, the folder is NOT ready. Say which one is missing and why. Every file must be a printable PDF.

## Notes text (goes in the Deal Jacket "Deal Notes" box AND the blank lower area of the Guest Sheet)

Exactly two lines. Leave the VCI Bulletin field BLANK.
```
Lease 36 mo | $2-3k down | 12-15k mi/yr | Costco Gold Star
Private incentive: Bulletin <bulletin>, code <code>, $<amt> on <model> ($<alt> other models), exp <date>.
```
- Line 1 = term | down | miles | Costco status, from the customer's own words in the conversation.
- Don't add Target, Current-vehicle or Wants lines; the salesperson cut them.
- Drop the Costco part if not a member. Drop line 2 if there's no private incentive.

**Costco:** only the 2026 Taos, Atlas and Tiguan carry the extra Costco incentive. When a customer shops one of those, ask in a normal qualifying reply whether they're a Costco member, and Gold Star or Executive. Don't mention Costco for other models. There's no lookup; the answer only goes on the sheet.

## Procedure

1. **Read the DriveCentric conversation.** Note models, trim and seat limits, lease or buy, term, down, miles, and Costco status. The vehicle on the Open Deal (stock #, VIN) is what the Documents dialog pre-fills. Ask the salesperson before making extra sheets for other models the customer mentioned.
2. **Private incentive PDF (Mastermind).**
   - Go to `dealer.automotivemastermind.com/privateincentivelookup` (sidebar $ icon).
   - Type the Last Name. Pick the "VIN Currently Owned" radio, enter the VIN from the DriveCentric Garage, then Search.
   - Confirm the redemption code text is on the page, then save it: `Page.captureScreenshot` with captureBeyondViewport, then `sips -s format pdf`. Check the text first because printToPDF can capture a stale page.
3. **Deal Jacket and Guest Sheet (DriveCentric).**
   - Open the customer via Quick Search in a NEW tab you own. Go to Actions, Documents, tick both forms, then PRINT. An Apryse viewer opens in a cross-origin iframe (`cdn-prod-document.drivecentric.io`).
   - Attach to it: `Target.getTargets` (type=iframe, url contains the customerId), then `Target.attachToTarget(flatten=True)`, then evaluate with that session_id. Poll until `WebViewer.getInstance().Core.annotationManager.getFieldManager().getFields().length > 0`.
   - Set fields with `fm.getField(name).setValue(v)`:
     - `FIELD_ID` = Deal Notes (page 1)
     - `FIELD_ID` = VCI Bulletin (leave blank)
     - `TradeVehicleYear/Make/Model/VIN` = the car being turned in (page 2)
   - The guest sheet's lower area has no field. Add `new Core.Annotations.FreeTextAnnotation()` with PageNumber 2, X 48, Y 290, W 516, H 60, FontSize "11pt", black, StrokeThickness 0. Set it with `setContents(notes)`, then `addAnnotation` and `redrawAnnotation`.
   - Export each page separately: `exportAnnotations({widgets:true,fields:true})`, then `doc.getFileData({xfdfString, flatten:true})`, then `Core.createDocument`, then `removePages([other page])`, then `getFileData`. Base64 it back and write the PDF.
   - Check: `qlmanage -t -s 1000 -o <scratch> file.pdf`, then look at the PNG.
   - Edits live only in that viewer session. If the viewer was closed, reopen Documents and set everything again; don't try to patch the old PDF.
4. **Customer Buyout (Volkswagen Direct).**
   - Go to `volkswagendirect.com/stdpl/home2.html`, then Login. The sign-in form is at `oliq.iam.karglobal.com`. Vault-fill it (the login is saved for that origin), Sign In, SEND CODE (SMS to the salesperson), enter_code, tick remember, then Verify. That lands on `volkswagendirect.com/oliq/#/page/HOME_PAGE`.
   - Call `cdp('Page.bringToFront')` after every navigation, and poll. The OPENLANE Stencil web components only hydrate in the foreground tab. In a background tab you get a blank page and an endless spinner.
   - Home, "Payoff Quote and Turn-In": enter VIN, Launch, then Mileage. Any number works for a quote. Continue.
   - The next screen shows the account, maturity date, base payment and remaining payments. Read them into notes.md. Use THIS base payment, not the customer's remembered number.
   - Then it asks for **Customer intent**. the salesperson's standing answer (12/7): ALWAYS pick **"No, the customer is not leasing/financing a new VW/Audi vehicle"**, then Continue. He only needs the PDF.
   - The next page lists purchase/turn-in options with prices. Select the **Customer Buyout - Residual Value** radio. Scroll to the bottom and click **Download PDF** ONLY. NEVER click **Continue** on that page, because it commits a purchase or turn-in.
   - Download PDF opens a new tab at `les.adesa.com/.../getVwfsUSPayoffQuote?...`. In that tab, `fetch(location.href,{credentials:"include"})`, base64 the bytes, save as `3 Customer Buyout.pdf`, then close the tab.
   - VW Direct login: vault handle `vault_XXXXXXXX` (origin oliq.iam.karglobal.com). Do the vault fill in the DEFAULT browser session, not a named one. It needs an SMS code from the salesperson unless the device is remembered.
5. **Tell the salesperson** "<Name> folder ready for Manager N" (or what's missing), plus the one-line ask.

## the salesperson's qualifying questions (ask them yourself, one per message, skip what's known)

1. Which model(s)? Is the entry trim OK, or a specific trim?
2. Lease or buy?
3. **If the customer says "same as my current lease" or "same deal":** don't ask term, miles or down. Open the Mastermind deal sheet. It shows their current or last lease: term, miles per year, money down, payment and lender. Use those for line 1 of the notes, and just confirm ("Same as now: 36 months, 10k miles, about $2k down?").
4. Otherwise ask: how many months, how much down, miles per year.
5. Target monthly payment.
6. For a 2026 Taos, Atlas or Tiguan only: Costco member, Gold Star or Executive?
7. Any trade-in? Year, model, and about what they owe.

Once the structure is known, build the folder yourself. Then flag one line: "<Name> folder ready for Manager N."

## New internet leads (the salesperson, 12/7): do this automatically

For every new internet lead assigned to the salesperson (Fullpath, Dealer Inspire, Cars.com, CarGurus, Autotrader, VWFS campaigns, Facebook):
1. **Read the lead message.** Note model, trim, transmission, color, new or used, purchase or lease, trade-in, timeline, and anything they say they don't want.
2. **Find the car.**
   - Match it to an in-stock unit using DriveCentric inventory (the car icon in the top bar). example-dealer.com blocks automation with Cloudflare, so don't scrape it.
   - Check the Open Deal vehicle has that **stock #**. If not, add it: Add, then Vehicles, search the stock #, attach it to the deal. The stock # on the deal is what the salesperson needs to build a proposal.
3. **Build the folder** with Deal Jacket + Guest Sheet. Add the Buyout only for a VW lease or loan return or trade, and the Incentive only if the DriveCentric Private Incentive panel shows an offer. Notes are 2 lines, each under about 95 characters so they don't run off the page:
   - Line 1: deal type | exact vehicle + stock # | must-haves or don't-wants
   - Line 2: delivery, tax, timeline, and what they asked for
4. **Qualify:** ask the missing questions from the list above, one per message.
5. **Get them in, don't send them over.**
   - If the customer did NOT ask for numbers, aim for an appointment: offer two specific times to see or drive the car. Don't volunteer pricing.
   - If they DID ask for numbers (an itemized offer, OTD), flag the salesperson: "<Name> folder ready for Manager N, wants itemized offer." Let the desk build the proposal. Never write prices yourself.
6. Flag one line: "<Name> folder ready for Manager N."

## Browser rules for deal work

- The cron jobs (:00 lead watch, :25 outreach) drive the same Chrome and switch tabs. Always open your own new tab, and never touch a tab with a composer open.
- `browser_vault` fill / enter_code act on the default browser session. A named `session=` browser won't receive vault fills, so do vault logins in the default session.
- Set the viewport to 1440x900 with `Emulation.setDeviceMetricsOverride`. The coordinates in browser-recipes.md assume it.

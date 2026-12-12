# Dealer system map: where deals and leads are

Mapped 2026-11-28. Counts change, but the locations stay the same.

## DriveCentric (app.drivecentric.com)
Top bar icons, left to right (x position at 1440 wide, y=30):
- 80 **Pipeline / Leads** `#/pipeline/sales/leads`: new internet leads (Costco, Autotrader, Cars.com, AutoFi, Dealer Inspire). Columns include First Response, Last Attempt, Next Task (Overdue), and Phone/Text/Email counts. "Fumbled" means no response in time. Check this first for new leads.
- 124 **Conversations** `#/conversations`: All / Unreplied / Negative / Ignored. Shows customer replies.
- 168 **Workplan** `#/workplan2/me`: daily tasks.
- 212 **Appointments** `#/appointments`.
- 256 **Inventory** `#/inventory`: about 939 vehicles (NEW/USED, stock #, price). Use it to confirm a car is still in stock before saying it is available.
- 300 **Mining** `#/mining`: the main lead source (see below).
- 344 **DriveScore** `#/drivescore`: leaderboard.
- 998 Add Customer (search by phone). 1048 Recent Customers.
- Sales Engagement Hub `#/pipeline/sales`: stage counts Engaged / Visit / Proposal / Sold / Delivered. The warning count = deals that need action.
- Left rail: bell (notifications), chat bubble (conversations), pin (visits).

### Mining lists (`#/mining`, click the tile title)
- **Orphans** (about 853 customers): customers whose original salesperson left. **All of them are Sales 1 = the salesperson**, and most were never contacted. This is the biggest untouched pool. Work it in small daily batches with a lease/loan hook from Mastermind.
- **Customers Coming out of Contract (<18 Months)**: finance, under 18 payments left. Lists payments left and payments made.
- Also: Open Deals, Yesterday's Visits/Proposals, Deliveries This Year (referrals), Birthdays This Month, Wish List, Reassigned.

## automotiveMastermind (dealer.automotivemastermind.com)
The top tabs don't respond to JS clicks. Go to the URLs directly.
- **Command Center** `/command-center`: counters (Campaign Activity, Website Activity, Showroom, Private Incentive, Service Arrivals, Service Appointments, Payment Due, Birthdays, Anniversaries, Deal Assignments). **Fritz Insights** "View these opportunities" lists. Saved Filters (Private incentive customers, Engaged with an offer, Upcoming Lease Maturities). Focus cards (BPS + reason).
- **Service** `/service`: today's service drive (Drive / Appointments / Recent Service), with BPS, RO status, assignee, trade value T and equity E. Rows with assignee "Orphan Mastermind" and high BPS = walk-up chances for the salesperson in the drive.
- **Acquire** `/acquire`: about 1,470 **conquest** opportunities (website visitors, not current owners), Unassigned + Not Contacted, BPS 89-100, sorted by Last Visited. A second big lead pool. Check DriveCentric by name/phone for ownership first.
- Deal sheet `/dealsheet/<VIN>/DEALERCODE/offer/1/<lease|finance>/bps`: Behavior Drivers (Good to Mention / Neutral / To Avoid), current vs replacement payment.
- Search box at about (493,30). Clear it with the X at about (633,30). First result at about (450,75).

## Where to look, in order
1. DriveCentric Conversations (Unreplied) + Leads (new and Overdue).
2. Workplan tasks.
3. Mastermind Fritz Insights + Focus.
4. Mastermind Service drive: high-BPS orphans or the salesperson's customers in today.
5. DriveCentric Mining: High Interest (his), then Orphans batch, then Coming out of Contract.
6. Mastermind Acquire: newest Last Visited, high BPS, unassigned.

# Dealership AI Agent

An autonomous AI sales assistant for a car-dealership salesperson. It runs on [Hermes Agent](https://hermes-agent.nousresearch.com/docs) and works the salesperson's CRM and prospecting tools in a real browser, the same way a person would.

## What it does

- **Prospecting (about 100 outreaches a day).** It pulls high-score prospects from automotiveMastermind (equity, lease-end, mailer responders, orphan customers). It checks DriveCentric for an existing record, creates the lead if there isn't one, and sends a personal opt-in text and email.
- **Replies and lead watch (hourly).** It answers customer texts: opt-in YES follow-ups, qualifying questions, appointment times, inventory facts, Spanish replies, and lease-account questions. It also answers Facebook Marketplace buyers.
- **Deal folders.** When a customer's deal structure is known, it builds a printable folder for the sales manager: Deal Jacket, Guest Sheet, Customer Buyout (VW Direct payoff quote), and the Private Incentive certificate.
- **Safety rules.** It reads the full customer history before every send. It never invents prices, never takes a coworker's live deal, respects STOP / Do-Not-Call, and only sends numbers the desk already approved. It flags the human only when it really needs him.

## Repo layout

| Path | What it is |
|---|---|
| `skill/SKILL.md` | The main operating rules the agent follows |
| `skill/references/deal-building.md` | How the deal folder is built: the 4 documents, notes format, qualifying questions |
| `skill/references/browser-recipes.md` | Browser automation recipes for DriveCentric and Mastermind |
| `skill/references/facebook-marketplace.md` | Marketplace buyer-chat procedure |
| `skill/references/system-map.md` | Where leads and deals live in each system |
| `cron/` | The two scheduled jobs: outreach and lead watch + replies |
| `helpers/` | Python helpers used inside browser runs |

## Privacy

Everything was scrubbed before publishing. Customer names were replaced with "Customer N" or "the customer", coworkers with "Manager N" and similar labels, and phones, emails, VINs, addresses, account numbers and login handles with placeholders. No passwords or API keys are included; logins live in an encrypted vault that isn't part of this repo.

## Stack

Hermes Agent (Claude) · browser automation over CDP · DriveCentric CRM · automotiveMastermind · VW Direct (OPENLANE) · Apryse WebViewer (PDF form fill) · cron scheduling

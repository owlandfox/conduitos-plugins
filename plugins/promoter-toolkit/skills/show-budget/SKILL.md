---
name: show-budget
description: Build an electronic music event budget with ticket tiers, VAT, ticketing fees and costs, and work out the break-even point and profit at different sell-through levels. Use when a promoter asks if a show will make money, how many tickets they need to sell, how to price tiers, or for a P&L for a night.
---

# Show budget and break-even

All arithmetic goes through `scripts/budget.py` (Python 3, standard library only). Never do the sums yourself.

## 1. Collect the inputs

Ask in one go for what's missing:
- Currency, venue capacity, comps / guest list.
- Ticket tiers in sale order: name, face value, allocation.
- Tax: are face values tax-inclusive (normal in the UK/EU), and the rate (UK VAT 20%).
- Ticketing fee: the share of face value the platform keeps if the promoter absorbs it (0 if fees are added on top for buyers).
- Costs: talent (guarantees, travel, hotel, hospitality), venue hire, production (sound, lights, crew), security, staff, marketing, insurance, licensing (e.g. PRS), anything else. Use the promoter's figures. Never invent typical costs; mark missing ones as gaps.
- Optional: bar or merch income per head that the promoter keeps, and a target profit.

## 2. Run it

Write the inputs as JSON (schema in the script's docstring) and run:

```bash
python3 scripts/budget.py budget.json
```

## 3. Report

- Total costs, net ticket price per tier (after tax and fees), break-even tickets and sell-through %.
- A scenarios table: 25 / 50 / 75 / 90 / 100% sell-through, tickets, revenue, profit.
- Any warnings from the script, in plain words.
- Two or three levers with their effect, re-running the script for each (e.g. move 100 tickets from Early to Tier 2, drop a cost line). Show the new break-even.

State assumptions plainly: tiers sell in order, comps earn nothing, bar income is the promoter's net share.

For artist demand and audience size, use the lineup-research skill. For an offer to an artist, use artist-offer.

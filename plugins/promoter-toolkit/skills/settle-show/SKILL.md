---
name: settle-show
description: Settle an electronic music event after the show by working out box office, tax, ticketing fees, agreed expenses and the artist payout for flat, versus, plus or door deals, with a clear settlement sheet. Use when a promoter needs to settle with an artist or agent, check a payout, or see how a deal would pay out at a given attendance.
---

# Settle the show

All arithmetic goes through `scripts/settle.py` (Python 3, standard library only). Never do the sums yourself.

## 1. Collect the inputs

- Tickets sold by tier with face value (from the ticketing report), and comps.
- Tax: tax-inclusive face values or not, and the rate. Ticketing fee % the promoter absorbs.
- Agreed expenses: only the costs the deal allows to be deducted, with amounts. Keep the artist's guarantee out of this list.
- The deal: type (`flat`, `vs`, `plus`, `door`), guarantee, artist %, and for plus deals the promoter profit % (ask; 15% is a common starting point, but use the contract).

If the offer was drafted with the artist-offer skill earlier, reuse its terms.

## 2. Run it

```bash
python3 scripts/settle.py settlement.json
```

Input schema and deal definitions are in the script's docstring.

## 3. Settlement sheet

Present it in the order an agent expects:

1. Tickets by tier: sold, gross, tax, fees, net. Then attendance (paid + comps).
2. Gross and net box office.
3. Expenses, itemised, and net after expenses.
4. The deal and the workings, line by line from the script.
5. **Artist payout**, less any deposit already paid = **balance due**.
6. Promoter result.

Flag anything to check: a loss, a door deal that pays nothing, or expenses that look unusual for the deal. To compare deal types for the same night, run the script once per deal and show them side by side.

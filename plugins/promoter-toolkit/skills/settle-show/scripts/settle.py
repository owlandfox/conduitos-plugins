#!/usr/bin/env python3
"""Night-of settlement for one headliner deal. Reads JSON on stdin (or a file path argument), writes JSON to stdout.

Input:
{
  "currency": "GBP",
  "tickets": [{"tier": "Early bird", "price": 15, "sold": 150}, ...],   # paid tickets, face value
  "comps": 40,
  "prices_include_tax": true,
  "tax_rate": 0.20,
  "ticketing_fee_pct": 0.0,
  "expenses": [{"name": "Venue hire", "amount": 2500}, ...],   # agreed show costs, NOT the artist's guarantee
  "deal": {
    "type": "flat" | "vs" | "plus" | "door",
    "guarantee": 3000,
    "pct": 0.80,                  # artist's share (vs, plus, door)
    "promoter_profit_pct": 0.15   # plus deals: promoter profit on (expenses + guarantee) before the split
  }
}
Deals:
  flat  guarantee only.
  vs    the greater of the guarantee or pct of net (net box office minus expenses).
  plus  guarantee, plus pct of whatever net box office exceeds the split point
        (expenses + guarantee + promoter profit).
  door  pct of net (net box office minus expenses), no guarantee.
"""
import json, sys

def load():
    raw = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    return json.loads(raw)

def r(x):
    return round(x, 2)

def main():
    d = load()
    tax, fee = d.get("tax_rate", 0), d.get("ticketing_fee_pct", 0)
    incl = d.get("prices_include_tax", True)
    lines, gross, nbo = [], 0.0, 0.0
    for t in d["tickets"]:
        g = t["price"] * t["sold"]
        ex = g / (1 + tax) if incl else g
        net = ex * (1 - fee)
        gross += g
        nbo += net
        lines.append({"tier": t["tier"], "sold": t["sold"], "gross": r(g), "tax": r(g - ex if incl else ex * tax), "ticketing_fees": r(ex * fee), "net": r(net)})
    expenses = sum(e["amount"] for e in d.get("expenses", []))
    deal = d["deal"]
    kind, g, pct = deal["type"], deal.get("guarantee", 0), deal.get("pct", 0)
    net_after_expenses = nbo - expenses
    steps = []
    if kind == "flat":
        pay = g
        steps.append(f"Flat guarantee: {r(g)}")
    elif kind == "vs":
        share = pct * net_after_expenses
        pay = max(g, share)
        steps.append(f"{pct:.0%} of net ({r(net_after_expenses)}) = {r(share)}; guarantee {r(g)}; pay the greater: {r(pay)}")
    elif kind == "plus":
        pp = deal.get("promoter_profit_pct", 0.15)
        split = (expenses + g) * (1 + pp)
        bonus = pct * max(0.0, nbo - split)
        pay = g + bonus
        steps.append(f"Split point = (expenses {r(expenses)} + guarantee {r(g)}) x {1 + pp:.2f} = {r(split)}")
        steps.append(f"Above split: {r(max(0.0, nbo - split))} x {pct:.0%} = {r(bonus)} bonus; pay guarantee + bonus = {r(pay)}")
    elif kind == "door":
        pay = max(0.0, pct * net_after_expenses)
        steps.append(f"{pct:.0%} of net ({r(net_after_expenses)}) = {r(pay)}")
    else:
        sys.exit(f"Unknown deal type: {kind}")
    promoter = nbo - expenses - pay
    sold = sum(t["sold"] for t in d["tickets"])
    json.dump({
        "currency": d.get("currency", ""),
        "paid_tickets": sold,
        "comps": d.get("comps", 0),
        "attendance": sold + d.get("comps", 0),
        "gross_box_office": r(gross),
        "net_box_office": r(nbo),
        "by_tier": lines,
        "expenses": r(expenses),
        "net_after_expenses": r(net_after_expenses),
        "deal": deal,
        "workings": steps,
        "artist_payout": r(pay),
        "promoter_result": r(promoter),
        "warnings": [w for w in [
            "Promoter loss on this show." if promoter < 0 else None,
            "Door deal with net below zero: the artist earns nothing." if kind == "door" and net_after_expenses <= 0 else None,
        ] if w],
    }, sys.stdout, indent=2)
    print()

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Show budget and break-even. Reads JSON on stdin (or a file path argument), writes JSON to stdout.

Input:
{
  "currency": "GBP",
  "capacity": 600,                       # licensed capacity
  "comps": 30,                           # guest list / free tickets (use capacity, earn nothing)
  "tiers": [{"name": "Early bird", "price": 15, "allocation": 150}, ...],  # face value, in sale order
  "prices_include_tax": true,            # UK/EU face values usually include VAT
  "tax_rate": 0.20,                      # VAT / sales tax on tickets
  "ticketing_fee_pct": 0.0,              # share of face value the ticketing platform keeps (0 if passed to buyers)
  "costs": [{"name": "Talent", "amount": 4000}, ...],   # every fixed cost, including artist guarantees
  "secondary_per_head": 0,               # optional promoter's net bar/merch income per attendee
  "target_profit": 0                     # optional profit to plan for
}
Tiers sell in order. Revenue counts net ticket income: face value without tax, minus the ticketing fee.
"""
import json, math, sys

def load():
    raw = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    return json.loads(raw)

def net_price(price, d):
    ex_tax = price / (1 + d.get("tax_rate", 0)) if d.get("prices_include_tax", True) else price
    return ex_tax * (1 - d.get("ticketing_fee_pct", 0))

def revenue_at(n, d, tiers):
    """Net ticket revenue when n paid tickets are sold, filling tiers in order."""
    left, total, sold_by_tier = n, 0.0, []
    for t in tiers:
        k = min(left, t["allocation"])
        total += k * net_price(t["price"], d)
        sold_by_tier.append({"tier": t["name"], "sold": k})
        left -= k
    return total, sold_by_tier

def main():
    d = load()
    tiers = d["tiers"]
    cap = d["capacity"]
    comps = d.get("comps", 0)
    sellable = min(sum(t["allocation"] for t in tiers), cap - comps)
    costs = sum(c["amount"] for c in d.get("costs", []))
    target = costs + d.get("target_profit", 0)
    sph = d.get("secondary_per_head", 0)
    income = lambda n: revenue_at(n, d, tiers)[0] + sph * (n + comps)

    def tickets_for(goal):
        for n in range(0, sellable + 1):
            if income(n) >= goal - 1e-9:
                return n
        return None

    be = tickets_for(costs)
    tgt = tickets_for(target) if d.get("target_profit") else be
    scenarios = []
    for pct in (0.25, 0.5, 0.75, 0.9, 1.0):
        n = math.floor(sellable * pct)
        rev, by_tier = revenue_at(n, d, tiers)
        inc = rev + sph * (n + comps)
        scenarios.append({
            "sell_through_pct": round(pct * 100),
            "tickets_sold": n,
            "net_ticket_revenue": round(rev, 2),
            "secondary_income": round(sph * (n + comps), 2),
            "profit": round(inc - costs, 2),
            "by_tier": by_tier,
        })
    out = {
        "currency": d.get("currency", ""),
        "total_costs": round(costs, 2),
        "sellable_tickets": sellable,
        "net_price_by_tier": [{"tier": t["name"], "face": t["price"], "net": round(net_price(t["price"], d), 2)} for t in tiers],
        "break_even_tickets": be,
        "break_even_sell_through_pct": round(be / sellable * 100, 1) if be is not None and sellable else None,
        "tickets_for_target_profit": tgt,
        "max_profit_at_sellout": scenarios[-1]["profit"],
        "scenarios": scenarios,
        "warnings": [w for w in [
            None if be is not None else "Never breaks even, even at sell-out: cut costs or raise prices.",
            "Allocations exceed capacity minus comps; extra tiers are not counted." if sum(t["allocation"] for t in tiers) > cap - comps else None,
        ] if w],
    }
    json.dump(out, sys.stdout, indent=2)
    print()

if __name__ == "__main__":
    main()

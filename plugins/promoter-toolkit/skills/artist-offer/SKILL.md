---
name: artist-offer
description: Draft a booking offer to a DJ or electronic artist's agent, covering the fee and deal type (flat, versus, plus, door), set details, radius clause, hospitality, travel and payment terms. Use when a promoter wants to make, write, structure or review an offer to book an artist.
---

# Artist offer

Write a clear, professional offer an agent can accept, counter or decline quickly.

## Gather

Ask for what's missing:
- Artist, event name, date, city, venue and capacity, ticket prices.
- Deal: flat guarantee; guarantee **versus** a % of net; guarantee **plus** a % of net above a split point; or a door deal. Currency, and whether the fee is inclusive or exclusive of VAT and withholding tax.
- Set: slot, set length, billing (headline, co-headline, support), other acts.
- Travel and accommodation: buyout or promoter-booked, flights from where, hotel nights, ground transport.
- Hospitality / rider basics, radius clause (distance and days either side), announce date, deposit (commonly 50% on contract) and balance timing.
- Expiry date for the offer.

If the ConduitOS connector is available, use `get_artist` for context on chart standing and audience, quoting figures with their date. Don't use it to justify a fee: it has no fee data, so never suggest market rates.

## Write the offer

Use this structure:

1. **Header:** Offer for <Artist>, <Event>, <Date>, valid until <expiry>.
2. **Event:** venue, city, capacity, ticket prices, other acts, billing.
3. **Fee and deal:** the guarantee and deal type in one plain sentence, then the terms. For versus and plus deals, list exactly which expenses count, and the promoter profit %. Add one worked example at a realistic sell-through, using the settle-show skill's `scripts/settle.py` for the numbers.
4. **Set:** slot, length, set time to be confirmed.
5. **Travel and accommodation.**
6. **Hospitality.**
7. **Radius clause.**
8. **Payment:** deposit, balance, method; who pays tax and fees.
9. **Marketing:** announce date and approvals.
10. **Sign-off:** promoter name, company, contact.

Keep it to one page. Flag anything unusual (a wide radius, a short deposit window) so the promoter can decide whether to soften it. This is a commercial draft, not legal advice: the agent's contract governs.

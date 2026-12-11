# Promoter Toolkit

A Claude plugin for electronic music promoters and bookers, by [ConduitXR](https://www.conduitos.app). It connects Claude to the free, read-only [ConduitOS connector](https://www.conduitos.app/connector) for live chart and audience data, and adds five skills for running a show:

| Skill | Does |
|---|---|
| `lineup-research` | Shortlists artists for a night from current Beatport genre Top 10s, with Last.fm and Deezer audience figures and breakout picks |
| `show-budget` | Ticket tiers, VAT, fees and costs, giving break-even tickets and profit at 25–100% sell-through |
| `artist-offer` | Drafts an offer to an agent: flat, versus, plus or door deal, set, travel, radius, payment |
| `settle-show` | Settlement sheet and artist payout after the show, for every deal type |
| `event-announcement` | Social posts, RA listing, ticket blurb, email and press release, using real chart facts |

Budget and settlement sums run in small Python scripts (standard library only), so the numbers are exact.

## Install

In Claude Code:

```
/plugin marketplace add owlandfox/conduitos-plugins
/plugin install promoter-toolkit@conduitos
```

The plugin adds the ConduitOS MCP server (`https://www.conduitos.app/mcp`) automatically. It needs no account or API key.

## Try

- "Who should headline a 600-cap Afro House night in Manchester in March? Give me two support options charting ahead of their audience."
- "Here are my costs and tiers. What's my break-even?"
- "Draft an offer to <artist>'s agent: £3,000 versus 80% of net, 2-hour closing set."
- "We sold 150 early, 250 tier 2 and 170 final. Settle the plus deal."

## Data and limits

Chart and audience data is as of the date shown in each answer, with sources and links. Coverage is artists in a current Beatport genre Top 10. The toolkit has no fee data and makes no ticket-sales predictions: for demand forecasts by city and venue, see ConduitOS.

Budgets, offers and settlements are working drafts, not financial or legal advice.

## Privacy

See the [privacy policy](https://www.conduitos.app/privacy). Budget and settlement figures stay on your computer; only connector lookups reach ConduitOS.

## License

MIT

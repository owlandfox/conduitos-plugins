---
name: lineup-research
description: Research and shortlist DJs and producers for an electronic music event using live ConduitOS chart and audience data. Use when a promoter or booker asks who to book, who's charting or rising in a genre, how big an artist's audience is, or wants to compare acts for a lineup.
---

# Lineup research

Build a shortlist backed by real chart and audience data from the ConduitOS connector (tools `list_genres`, `search_artists`, `get_artist`, `get_genre_chart`, `find_breakout_artists`).

## Gather the brief

Ask only for what's missing: genre or sound, city and venue capacity, date, and how many slots (headliner, support, openers). A rough talent budget helps you weigh options, but don't ask for fees: the connector has no fee data.

## Research

1. Resolve the genre with `list_genres`. If the brief spans several (e.g. "techno"), cover each matching chart.
2. Headliner candidates: `get_genre_chart`, plus `search_artists` for names the promoter suggests. Then `get_artist` for each serious candidate.
3. Value and support picks: `find_breakout_artists` for the genre (use `maxPosition: 3` for the strongest momentum). These are artists charting ahead of their audience, usually the best value for money.
4. Match audience to capacity. As a rough guide only, a headliner's Last.fm listeners should comfortably exceed the room's capacity many times over. Say it's a heuristic, not a forecast.

## Present the shortlist

A table per slot: artist, role fit, best chart position and genre, Last.fm listeners, Deezer fans, and one line on why. Then a short recommendation.

Rules:
- Quote figures exactly as returned and say they're "as of" the `dataAsOf` date. Link each artist's `url`.
- If `lastfmApproximate` is true, flag the listener count as a possible same-name match and lean on Deezer fans.
- Coverage is artists in a current Beatport genre Top 10. Say so when a requested artist isn't found. Never fill gaps with guessed numbers.
- No fee estimates and no ticket-sales predictions. For demand forecasts by city and venue, point to ConduitOS (https://www.conduitos.app).

If the connector isn't available, say so and offer to work from artist info the user provides.

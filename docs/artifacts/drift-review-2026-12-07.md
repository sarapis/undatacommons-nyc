---
layout: default
title: Drift review — 2026-12-07
---

# Drift review — 2026-12-07

What moved on the UN Data Commons since the 16 Sep baseline, what it touches, and what needs a
decision. The full diff is [launch-diff-2026-12-07](launch-diff-2026-12-07). **Nothing has been
re-baselined and no published figure has been edited**; each item below waits for a person.

## The platform

- **Transport.** The MCP server now answers with a plain JSON body instead of an SSE stream.
  `probe/undc.py` read only SSE, so every call failed with "no data frame". Fixed.
- **Errors.** A failed tool call comes back as a normal result flagged `isError`, with the reason
  in `content`. The client used to discard it and return `{}`. That is the real cause of the
  "get_variable_metadata answers 200 with an empty structuredContent" trap recorded in CLAUDE.md:
  the server said `entity_dcids cannot be empty`, and the client threw the message away. The client
  now raises.
- **Tools, corpus, DCIDs.** The same six tools; 689 → 689 base indicators, none added or removed;
  all 12 crosswalk variables still resolve. Observation responses keep the columnar `data.rows`
  shape the probes already read. Every probe's parser was exercised against the live server and
  works through the fixed client.

## Data drift (14 of 57 series, 3 of 12 variables)

| Series | What changed | Graded | Touches a published figure? |
|---|---|---|---|
| PM2.5 in cities (`EN_ATM_PM25…DOU_CITY`), all 6 places | Four new years (2020–2023), **every earlier year revised**. US 2019: 7.572 → 7.664 | PROXY, tier 1 | **Yes** — see below |
| Slum share, urban (`EN_LND_SLUM…DOU_U`), 4 places | One new year (2024); earlier values revised (US 2000: 0.20 → 0.23) | CONTEXT | No (not charted) |
| Extreme poverty (`SI_POV_DAY1`), 4 places | One new year (2024); small revisions across the series | CONTEXT | No (not charted) |

Municipal waste is still empty for the US, Japan and Mexico, as it was at baseline.

## Decided (7 Dec 2026)

Devin chose to **move the PM2.5 card to 2023**: NYC 6.66 µg/m³ against 10.08 for US cities, #14 of
188. All three copies of `benchmarks.html`, `mcp/smoke.py` and the briefing were updated together,
and the launch baseline was reset to the revised state. The options below are kept as they were
put.

## What needed a decision

1. **The PM2.5 headline.** The briefing and demo say NYC ranks **#5 of 186** on city air quality
   in 2019, against a US comparator of **7.57**. On the revised data the same NYC value (6.6) ranks
   **#8 of 188** for 2019 and **#14 of 188** for 2023, the newest year, against a US comparator of
   **7.664** (2019). Options: update the card to the revised 2019 figures; move it to 2023; or keep
   2019 and say the UN has revised it. Whichever is chosen, all three copies of `benchmarks.html`
   change together and `mcp/smoke.py`'s 7.57 check is updated in the same commit.
2. **The baseline.** Run `python3 probe/launch_diff.py --set-baseline` once the above is accepted,
   so the next diff measures from the revised state.

## Not drift

`mcp/smoke.py` fails partway through today, but on calls to the **live sources**, not on its
checks: NYC Open Data returned `HTTP 503 Service unavailable` on one run, and a different call
failed on each of three runs. The same tool calls pass when re-run individually. Once both
services answer, the smoke test will stop at the PM2.5 check above, as it should.

---
layout: default
title: "Comparability pilot: five measures across What cities count's 39 cities"
author: Devin Balkind
date: 2026-12-07 12:00:00 -0500
---

**What changed.** [*What cities count*](https://joshgreenman1973.github.io/experiments/what-cities-count/)
checked 43 cities against 84 measures and recorded, for each cell, whether the city publishes the
measure and whether it meets a stated standard of detail and timeliness. It is the first hand-checked
grid of municipal data across that many cities, and the page embeds the whole grid as data. We took
five of the measures that have a UN Data Commons counterpart (road deaths, homicide, PM2.5, births,
deaths by cause) and graded all 39 fully checked cities against one comparison series each, under the
comparability spec. Results: **[the pilot](https://sarapis.github.io/undatacommons-nyc/artifacts/wcc-pilot-latest)**.

**What it revealed.**

- **His standard and comparability are different axes.** Of his full-standard cells, all 9 crash
  files and all 13 crime files can produce a comparable figure, but only 2 of 18 birth files and 1 of
  7 death files can. Going the other way, 24 crash cells and 13 crime cells he marks below standard
  can. Barcelona's police aggregate separates completed murders from attempts and negligent
  homicide, which is the UNODC split; Tokyo's yearbook crosses cause of death with age, which is the
  one table SDG 3.4.1 needs. Neither meets his standard.
- **Where births are counted moves the number by half.** San Francisco, 2024, births to women aged
  15-19: 133 by place of occurrence, 91 by mother's residence, both in the same state file.
- **Road deaths run on two clocks.** Japan and Taiwan count a death within 24 hours; most of Europe,
  the US federal count, Korea, Hong Kong and Australia use 30 days.
- **Catalog dates flatter the data.** Chicago's births file was re-saved in August 2026; its rows
  last changed in 2012. Socrata separates the two dates, and a freshness check should read the row
  date.
- **The UN side has gaps of its own.** Taiwan has no observations on any of the five indicators and
  Hong Kong none on three; the road-death series is a single year.

**Along the way the UN platform moved.** The MCP server now answers with a plain JSON body rather
than SSE, which `probe/undc.py` read as "no data frame" on every call. Fixing that exposed an older
fault: the client turned a failed tool call (a result flagged `isError`) into an empty answer, which
is what produced the "metadata silently empty" trap recorded in September. It now raises. With the
client fixed, every probe parses the live server unchanged, the launch diff's self-test passes
10/10, and the diff itself finds **real data drift**: the PM2.5-in-cities series gained 2020–2023
and was revised in every earlier year. On the revised data NYC's 2019 air-quality rank moves from
#5 of 186 to **#8 of 188**. That needs a decision before the demo or baseline changes:
[drift review](https://sarapis.github.io/undatacommons-nyc/artifacts/drift-review-2026-12-07).
NYC Open Data's intermittent 503s, which broke the smoke test, are now retried; it passes 32/33,
the one failure being that PM2.5 figure.

**What it means next.** The grades are drafts written by Claude: 3 to 7 per measure were checked
against the file, the rest graded from his notes, a published national rule, or marked needs-check
with the fact that would move them. Before any of it goes to him, a person should review the
grades, and the 53 needs-check cells should be worked down, starting with the death clocks. The
pilot also makes a concrete offer to the author: his grid plus a comparability column, a boundary
note and a measured data date.

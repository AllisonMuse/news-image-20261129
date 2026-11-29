# news-image-20261129 — first edition

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/AllisonMuse/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/AllisonMuse/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

The World in One Day — 29 November 2026, first edition. An entry for
make.fun's [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
bounty ($100 in USDC, top 50 paid).

Built to the 26 November winner's craft, as the 27 November third
edition was: a four-column newspaper broadsheet, 40 verified stories
across 9 regions and 23 fields, 12 large illustrated headlines (each
with a dateline, a verification tag, a headline, a two-line summary and
a WHY IT MATTERS line), a story-locator map with numbered pins, a
round-the-world strip, a DATE CHECK box, a HOW SURE source column, a
stats strip, and an "Also on Sunday" index of the remaining 28 stories.
`draw.py` (Python 3, Pillow) draws `entry.png` — a 1024×1024 picture.
`main.ts` (Node 22, standard library only) validates `entry.png` (PNG, at
most 1 MiB, at most 1024×1024) and copies it into the output directory
the grader provides, leaving it world-readable (mode 0644).

## Run it

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The stories

Every story below was first reported on 29 November 2026 (Taipei
time). Events that happened late on 28 November but were first reported
on 29 November are noted as such. Claims that are unconfirmed are
marked as claims, not facts. Tags: OFFICIAL = stated by an authority;
CLAIM = attributed, unconfirmed; CLOSE = final reported price;
REPORT = press report. Full sources are in SOURCES.md.

### North America
1. Quake rattles Los Angeles — magnitude 5.0 off Manhattan Beach; struck Saturday morning, LA time. Source: AFP, via Manila Times.
2. Macy's parade gets a second chance — the postponed 100th Thanksgiving parade is restaged on Sunday. Source: Manila Times.
3. Trump defies critics over Putin G20 invite. Source: Daily Telegraph NZ.
4. Trump's press secretary out after five days. Source: Daily Telegraph NZ.
5. Fake pollsters fool US media with made-up surveys. Source: Daily Telegraph NZ.

### Middle East
6. Saudi, Houthis trade strikes on capitals — Houthis claim five attacks; the coalition says it downed four missiles. Source: AFP, via Manila Times; Al Jazeera live blog.
7. US strikes alleged Iran blockade runner — the US military disables a ship it says tried to breach the blockade. Source: Daily Telegraph NZ.
8. Egypt backs Saudi Arabia against Houthis — Cairo pledges military support. Source: Daily Telegraph NZ.
9. Netanyahu offers unity deal, Eisenkot first as PM. Source: BBC.
10. Musk tech "used in strike that killed Russian students" — investigators' claim, unverified. Source: Daily Telegraph NZ.
11. Erdogan approves Mecca defence pact — Türkiye formally approves the joint defence deal. Source: school-assembly roundup of 29 November.
12. Armed men seize cargo ship off Yemen — UK maritime agency reports. Source: Qatar Tribune.

### Europe
13. Spain votes in snap election — polls tip a right-wing coalition with the far right. Source: Straits Times and Al Jazeera.
14. Russia, Ukraine strike energy infrastructure. Source: Qatar Tribune.
15. Russia says it downed 1,200 Ukraine drones — Moscow's claim. Source: AFP, via Manila Times.
16. Drone fire hits St Petersburg oil terminal. Source: Daily Telegraph NZ.
17. Putin meets Trump envoy in St Petersburg. Source: Daily Telegraph NZ.
18. Protesters clash with police in Milan. Source: Daily Telegraph NZ.

### East Asia
19. Taiwan votes: DPP flips six seats — KMT 11, DPP 10, independent 1. Source: Focus Taiwan, Central Election Commission data.
20. Taiwan nuclear referendum passes — 7.43m yes to 4.55m no. Source: Focus Taiwan, Central Election Commission data.
21. Taipei mayor Chiang wins second term — 53.7% against Puma Shen. Source: Focus Taiwan.
22. Seoul watches for a possible Kim visit to China. Source: Manila Times.
23. China's puffer-jacket push meets resistance. Source: Reuters, via Manila Times.
24. China tests new Taiwan landing tactics in coastal drills. Source: school-assembly roundup of 29 November.

### South Asia
25. India widens crackdown on tainted bottled water. Source: Manila Times.
26. Delhi protest leaders detained ahead of rally. Source: Daily Telegraph NZ.
27. India proposes Lok Sabha seat freeze to 2051. Source: school-assembly roundup of 29 November.

### Oceania
28. All Blacks take Nations Championship third place. Source: Daily Telegraph NZ.
29. Euthanasia deaths surge 243% in Western Australia. Source: Daily Telegraph NZ.

### Africa
30. Ethiopia–Tigray fighting intensifies. Source: Qatar Tribune.
31. Somalia sets date for delayed presidential vote. Source: Daily Telegraph NZ.

### Latin America
32. Court rejects Argentina bid to stop UK oil work. Source: Qatar Tribune.
33. El Niño floods swamp cities in Peru. Source: AFP, via Manila Times.
34. Peru military helicopter crash kills eight. Source: AFP, via Manila Times.

### Sport
35. Alcaraz sends Spain into Davis Cup final — 2–0 over Britain. Source: The Hindu.
36. Gukesh–Sindarov Game 4 drawn, scores level 2–2. Source: The Hindu.
37. Pant passes Stokes for most Test sixes. Source: school-assembly roundup of 29 November.
38. Russell beats champion Antonelli to Qatar pole. Source: BBC.
39. Brentford thrash Man Utd in Pochettino debut. Source: Daily Telegraph NZ.
40. Lyon dropped from Australia Test series. Source: school-assembly roundup of 29 November.

## Timing notes

This edition was built at about 08:10 Taipei time on 29 November,
when the day was barely an hour old in UTC. The verified pool was
thin that early, so the paper leans on overnight results first
reported on 29 November (Taipei time): Taiwan's local elections and
nuclear referendum, counted overnight; the Los Angeles quake, which
struck Saturday morning, Los Angeles time; and the previous evening's
Gulf fighting, reported in Asia on 29 November. Spain votes today;
its results come after polls close at 20:00 Madrid time, so the paper
reports the vote itself, not a result. A later edition can add the
day's results as they land.

Left out on purpose — not 29 November news: Putin commissioning the
submarine Perm (27 November); the Iranian rial's record low (reported
28 November); the Karachi building-collapse toll rising to 11
(reported 28 November); the Victorian Liberals' landslide (election
called 28 November). These four are listed in the DATE CHECK box.

## License

MIT — see LICENSE.

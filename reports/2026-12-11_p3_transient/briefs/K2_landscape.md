# Codex brief K2: comparison table of work on interactive uplink video and edge offloading under cellular transients (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` and `~/research-skills/skills/tai-paper/02_literature.md` (search rules; follow them).

Lane folders:
- notes and PDFs: `~/papers/r2/p3tr/K2/`, PDFs outside Git;
- report: `K2/`.

Reuse first:
- `~/papers/r2/p3e2/K1/` (43 sources, `sources.csv`, PDFs);
- `~/papers/r2/p3disc/G1_ws/in/` (46-source survey).

## Question
Which recent systems (2021–2026; older only as the direct origin) handle **short-term capacity drops, handovers or mobility** for interactive video or edge offloading over 4G/5G? What exactly do they decide, from which signals, on what time scale, evaluated on which traces? Where are the empty cells?

## Table (one row per system or paper, fixed columns; fill every cell or write "not reported")
| Column | Content |
|---|---|
| Identity | system or paper, venue, year, DOI or arXiv ID, version read |
| Application | RTC video, AR, teleoperation, cloud gaming, video analytics |
| Direction | uplink or downlink |
| Decision | bitrate, frame rate or resolution, frame drop or skip, FEC, RAN scheduling, edge site, edge compute scheduling, several |
| Signals | delay gradient, loss, RAN PHY or MAC information, prediction, application feedback |
| Reaction | time scale of the reaction, and the transient types handled (handover, fade, cross-traffic, outage) |
| Edge compute | modelled jointly with the radio (yes or no) |
| Users | multiple users or contention (yes or no) |
| Evaluation | real network, testbed, emulator; named trace datasets and their mobility regimes |
| Baselines | the baselines used |
| Result | the main reported result, with a locator |

Then a short list:
- which **combinations of columns have no row** (for example "uplink + edge compute queue + handover transient + multi-user");
- for each empty combination, whether it is empty because nobody needs it or because it is hard. Cite evidence or write "not known".

Also list the **public uplink trace datasets** for 4G/5G (granularity, mobility, licence, year), since uplink traces are scarce.

## Rules
- Download open-access PDFs only. List paywalled sources for the author.
- Check DOI and arXiv IDs at the official source.
- Log every query (tool, filters, counts, kept, why) in `K2/SEARCH_LOG.md`.
- Reading level per source. Never write "novel" or "first".

## Output
- `K2/TABLE.md` (Vietnamese text, English column names);
- `K2/table.csv`;
- `K2/SEARCH_LOG.md`;
- `K2/sources.csv`;
- `K2/SHA256SUMS`.

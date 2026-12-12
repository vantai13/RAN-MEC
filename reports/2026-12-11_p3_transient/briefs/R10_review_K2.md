# Codex brief R10: independent review of K2 (comparison table) and of G3's unchecked leads, 11/12/2026

From Claude for Doan Van Tai. You did not produce K2 or G3. Read first:
- `briefs/COMMON.md` and `briefs/K2_landscape.md`;
- `K2/CHOICES.md`, `K2/REPORT.md`, `K2/TABLE.md`, `K2/table.csv`, `K2/sources.csv`, `K2/SEARCH_LOG.md`;
- `G3/ANSWER.md` and `G3/CLAUDE_NOTE_ON_G3.md`;
- `~/research-skills/skills/tai-paper/02_literature.md` (search rules).

Lane folders:
- scratch and PDFs: `~/papers/r2/p3tr/R10/` (you may read K2's PDFs in `~/papers/r2/p3tr/K2/`; download open-access PDFs only);
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R10/`.

Everything else is read-only. Laptop only. No pirate libraries, no e-mails.

## 1. Identity checks at the official source
For **GBR-CC, SMEC, ARMA, Comp-HO, TARMM, PAAF/RuralUL, Teleop5G, Pendulum, EdgeWarp, Prognos**, and five more rows chosen at random (record the seed):
- check the DOI or arXiv ID, venue, year and version at Crossref, arXiv, ACM DL, IEEE Xplore or USENIX;
- label each VERIFIED, WRONG (with the right value) or NOT FOUND.

## 2. Claim checks against the PDF
For every row that K2's REPORT.md quotes with a number (GBR-CC, SMEC, ARMA, Comp-HO, TARMM, RuralUL), and four more rows chosen at random:
- open the PDF at the cited § / figure / table;
- check the number, the baseline it is compared against, the conditions (mobility regime, network, number of UEs), and the locator;
- label each VERIFIED, WRONG LOCATOR, WRONG CLAIM or NOT FOUND.

Pay special attention to **GBR-CC**:
- what it decides;
- which signals it reads (grant/BSR from the modem: which modem API?);
- which transients it was evaluated on (walking, driving, handover, cell load);
- what it does not cover (edge compute, multiple UEs sharing a GPU, handover).

Then say whether a fast uplink rate controller of this kind already removes most of the late frames in the regimes it was tested on.

## 3. The empty combination
K2 says no checked source measures, on a commercial 4G/5G network, per-frame late share around handovers jointly with the destination GPU queue and several UEs.
1. Run a targeted counter-search (2021–2026, recent first): at least four queries across ACM DL, IEEE Xplore, arXiv and USENIX, plus backward and forward snowball from Comp-HO, TARMM and GBR-CC.
2. Log every query in `R10/SEARCH_LOG.md` (tool, filters, counts screened, kept, why).
3. For each source that comes close, say which column it misses.
4. State whether the empty cell holds in the sources checked. Never write "novel" or "first".

## 4. G3's unchecked leads
For each lead G3 marked unchecked or did not cite with a locator:
- **systems:** GBR-CC (SIGCOMM '26), SAGE (SIGCOMM '26), RadioSight (MobiCom '26), Prognos (SIGCOMM '22), EdgeWarp;
- **datasets:** ULR-MC5G (IEEE DataPort 10.21227/xp31-0x80), CICV5G (Zenodo 10.5281/zenodo.17475688), Berlin V2X / MobileInsight, 5G-MeMU, Real-Time Uplink;
- the LTM / handover-interruption numbers G3 quotes.

For each lead, check:
- does it exist, and under that venue and year?
- does G3's sentence about it hold? Quote the locator.
- for each dataset: granularity, uplink fields (capacity vs app goodput vs per-packet latency), mobility regime, licence, size, and whether it is downloadable without registration.

Label each lead VERIFIED, PARTLY (say what differs), WRONG or NOT FOUND.

## Output
- `R10/REVIEW.md` (Vietnamese), with:
  - one table per part (item, claimed, checked, label, locator);
  - a short list of what most needs correction in K2 and G3;
  - the two public uplink datasets you judge most usable for measuring transient uplink capacity, with reasons;
- `R10/SEARCH_LOG.md` and `R10/sources.csv`;
- `SHA256SUMS`;
- the final message in Vietnamese.

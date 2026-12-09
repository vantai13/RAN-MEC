**Người thực hiện** Codex (job S3, theo brief do Claude soạn). Tác giả chưa đọc.

# Search and screening log

08/12/2026. Research question: which pre-actuation checks can support an executable RAN–MEC change with ongoing service deadlines, and which reported gains concern a different objective or timescale?

Local-first procedure and corpus paths are recorded in [LOCAL.md](LOCAL.md). Started with S3-01 and its PDF bibliography, then ran the backward and forward citation searches below. Single-paper decisions required a named candidate action, a pre-actuation assessment or repair step, and primary evidence. The matrix also includes three relevant comparators for blocking migration, runtime SLO and telemetry validation. Scoped studies without enough decision or outcome evidence were deferred. The title screen retains the specific reason for each record in [search_records.json](search_records.json).

| Type and tool | Query / seed | Filter and cap | Returned and screened | Kept as first occurrence | Adjacent / excluded / access-limited / duplicate |
|---|---|---|---:|---:|---|
| Backward, paper_search `get_referenced_papers` (OpenAlex) | 10.1109/TNSM.2026.3652800 | No year filter, 60 requested | 30 | 1 | 12 / 16 / 1 / 0 |
| Forward, paper_search `get_citing_papers` (OpenAlex) | 10.1109/TNSM.2026.3652800 | No year filter, 30 requested | 5 | 3 | 1 / 0 / 0 / 1 |
| Keyword, paper_search `search_openalex` | xApp conflict detection mitigation O-RAN | 2023-01-01 to 2026-12-08, 28 | 28 | 2 | 15 / 8 / 0 / 3 |
| Keyword, paper_search `search_crossref` | network safe configuration rollout change verification what-if latency network maintenance digital twin | Proceedings article, 2023-01-01 to 2026-12-08, 30 | 30 | 0 | 15 / 12 / 2 / 1 |
| Keyword, paper_search `search_openalex` | network configuration verification network change deployment rollout network updates maintenance datacenter | 2023-01-01 to 2026-12-08, 25 | 25 | 1 | 6 / 18 / 0 / 0 |
| Keyword, paper_search `search_openalex` | edge computing service migration digital twin latency SLA what-if candidate deployment safe reconfiguration | Article, 2023-01-01 to 2026-12-08, 30 | 30 | 0 | 6 / 22 / 0 / 2 |
| Forward, paper_search `get_citing_papers` (OpenAlex) | 10.1109/NOMS56928.2023.10154393 | No year filter, 22 requested | 18 | 3 | 10 / 3 / 0 / 2 |
| **Total** | Seven auditable result lists | Kept includes records matched to the local library | **166** | **10** | **65 / 79 / 3 / 9** |

Calculation: 166 returned occurrences − 9 cross-query/edition duplicates = **157 distinct works** screened. Title punctuation, case, DOI and preprint/venue identities were reconciled, including the EuCNC/arXiv versions of the 6G counterfactual framework. The minimum of 60 is met using these batches alone. The other 18 rows in TABLE.csv came from targeted local and official-source checks. Local inventories, targeted web results, and failed calls are outside the 166/157 denominator.

## Targeted lookups and additional screenings

| Tool / query or publication path | Screened and disposition |
|---|---|
| Publisher, author, DBLP and programme pages / recent production change validation | Centralium (already in the bulk list), Crescent, Jingubang, CrystalNet and CrossCheck. Kept because they distinguish planning/verification cost, vendor-NOS emulation, expected network load and pre-decision input checks. |
| Publisher, author and institutional pages / dedicated RAN controls | TWINERGY, CausalTune, ZODIAC, OpenTwin, VeraRAN and TARMM. Kept for before-change policy validation, candidate ranking, conflict search, causal actuation order and handover feasibility. TWINERGY and the WiP poster describe one project. ZODIAC arXiv and MobiHoc describe one work. |
| arXiv, publisher, local PDFs / RAN–MEC service migration and latency | Retained EdgeWarp, SMEC and Stress2Twin for edge-side effect size or comparator design. Pallas and Zipper focus on moving state/connection execution. The two-timescale O-RAN paper and Chen et al.'s 2023 JSAC work were leads for predictive placement/migration, with pre-actuation per-frame admission unconfirmed. |
| paper_search Crossref known-title, three hits/query / ZODIAC, Runtime Safety Copilot, Traffic Prediction-Assisted Federated DRL | Returned 2 / 3 / 3. ZODIAC DOI used; relevant Copilot access-limited; retained no JSAC migration figure from metadata. Other hits had the wrong objective or record identity. |
| Paper tables and official sources / SLA and framework names | SafeSliceTwin and Zalat matched with the local PDFs. OpenTwin v2 corrects the title found in older v1 abstracts. EdgeWarp SEC title matched to the older arXiv copy used for Table 4/6. |

## Access, failure and verification log

- `scholar_search.get_paper_references` and `get_paper_citations` for the TNSM DOI plus `scholar_search.search_papers` for network rollout, year 2023–2026 and limit 30, were canceled because interactive approval was unavailable in exec mode. `paper_pilot.search_literature` for O-RAN xApp conflict/safe deployment (OpenAlex, 2023–2026, 25) returned the same approval error. OpenAlex paper_search calls supplied the citation chains and search records.
- `search_openalex` for “Validating Counterfactual What-If Analysis Edge Computing Resources digital twin Safeslicetwin” (2023–2026, cap 20) returned zero. Recovered the 6G-TWIN study through the TNSM forward chain and SafeSliceTwin through the local archive. An unverified Crescent OpenAlex ID lookup yielded no usable result and was excluded. Both have zero contribution to the denominator.
- Unpaywall returned no record for DP-DT, localized subspecification, the SDN knowledge-graph verifier and the Runtime Safety Copilot. Publisher links failed in this session. The access status and follow-up rationale are in [PAYWALLED.md](PAYWALLED.md).
- The QUB download for Ak et al. returned HTTP 403. Recovered via arXiv:2404.11394. The Sapienza server returned HTTP 403 for S3-01, and the identical verified local copy via the project folder supplied evidence. Publisher/modern repository endpoints for CausalTune returned HTTP 403. The University of Edinburgh Pure repository succeeded. No access restriction was bypassed.
- `pdftotext -layout` supplied the section, table and page evidence. Where needed, `pdftotext -f … -l …`, `pdfinfo`, DOI/DBLP/arXiv lookup and `cmp -s` established document identity, version and PDF validity. Bibliographic years use venue publication year where verified. No secondary-source gain was used for the close-paper comparison.
- Stopped after the screen exceeded the minimum and sources contributed a direct comparator or a usable negative finding for each component candidate. Recent-paper enrichment remains uneven across years and topics. The selected set is purposive and cannot estimate field-wide publication rates.

## Artifact and saved-data checks

- PASS, `python3` checked all 28 CSV IDs, every categorical token against the brief, a locator for each row, three matching Markdown appearances per ID, and 166 bibliographic screen decisions. The deduplicated count is 157.
- PASS, `pdfinfo` and `pdftotext -f 1 -l 1` could open all 28 referenced PDFs. All 11 new PDFs match the requested filename pattern and appear in the evidence matrix. `pdftoppm -f 11 -l 11` confirmed the TNSM delay precision/recall, throughput precision/recall and five timing samples against the rendered Table III and §VI-B.
- PASS, `python3` independently applied the 10-point and positive RBG-lower-bound conditions at both 100 and 200 ms to `RS_M10/screening.csv`. Both flag columns matched on 592/592 cells. The fixed-configuration flags were 2/592, both in G1 max-gap at release clock and loads 0.7 and 0.9. The reselected-configuration flags were 0/592. This is a saved-result check, with six train and six test seeds per cell in the production protocol.
- PASS, `python3` checked 7/7 requested files, all required Markdown headers and 57 local link occurrences.

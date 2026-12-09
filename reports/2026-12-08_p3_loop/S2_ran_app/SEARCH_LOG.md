**Người thực hiện** Codex (job S2, theo brief do Claude soạn). Tác giả chưa đọc.

# S2 search log · 2026-12-08

Question: which RAN/application levers survive strong deadline-aware baselines, and what evidence transfers to an active RAN–MEC cutover?

Local search preceded external queries. Commands used `find`, `grep -Ei`, Python's CSV reader and `pdftotext -layout`. Windows inventory returned 531 PDF/index paths (including duplicates, drafts and unrelated items). The Windows index and title/path hits were screened before opening Linux collections and the prior 218-paper table. These inventory counts are separate from the external screened denominator.

## Counted discovery and forward citations

Each candidate and reason is preserved in [SCREENED.csv](SCREENED.csv). Counts below are raw lane decisions. The normalized-title deduplication counts punctuation, accents and case uniformly. Local-only rows and standard documents are outside the 111 external-record count.

| ID | Tool, query and filters | Screened | Kept or outcome |
|---|---|---:|---|
| AX | paper_search arXiv, `(ti:XR OR ti:"extended reality" OR ti:"cloud gaming") AND (abs:5G OR abs:RAN OR abs:"PDU set") AND submittedDate:[202301010000 TO 202612082359]`, relevance, requested 25 (returned 20) | 20 | 9, including the preprint record for S2-09. Targeted reading selected set deadlines, XR coexistence, measured feedback and usable traces. |
| CX | paper_search Crossref, `PDU set aware XR radio scheduling 5G frame discard delay status reporting`, journal-article, 2023-01-01 to 2026-12-08 | 25 | 0 retained; one relevant optical-backhaul study for university retrieval. Other hits largely generic 5G/mMTC. |
| CM | paper_search Crossref, `XR edge handover migration cloud gaming radio rate feedback L4S`, same date/type filter | 25 | 1 retained, 2 duplicate records (S2-09 journal counterpart and same-title generic SaaS). |
| DB | paper_search DBLP, `XR RAN`, limit 25 | 0 | Empty result. A web/DBLP/DOI lookup resolved selected venues. |
| SS | scholar_search Semantic Scholar `5G XR edge radio scheduling frame deadlines XR traffic`, years 2023–2026, limit 25 | 0 | Tool canceled because interactive approval was unavailable in exec mode. |
| PL | paper_pilot search `5G XR PDU set radio frame scheduling O-RAN`, arXiv 2025–2026, newest first, limit 20 | 0 | Same interactive approval failure. |
| FW/FO | scholar_search forward `ARXIV:2412.10927`, limit 20, then paper_search OpenAlex forward with arXiv URL | 0 | scholar_search approval unavailable; OpenAlex parser accepts a DOI/OpenAlex ID, not an arXiv URL. Recovered with verified SEC DOI. |
| FZ | paper_search OpenAlex one-hop, `10.1145/3696348.3696878`, limit 15 | 15 | Wrong seed DOI, yielded data-center transport research; all discarded. No relevance claim relies on it. |
| CR | paper_search Crossref title query `EdgeWarp: Bringing Latency-Sensitive Applications to the Mobile Edge`, limit 3 | 3 | No exact title match; corrected with official SEC proceedings record. |
| FE | paper_search OpenAlex one-hop, verified EdgeWarp SEC DOI `10.1145/3769102.3770610`, limit 20 | 4 | 1 retained (TARMM); uses local v2. Pallas is adjacent LLM work and excluded. |
| OA | paper_search OpenAlex, `Application-Level Service Assurance with 5G RAN Slicing`, limit 3 | 3 | No exact Zipper title. USENIX proceedings used for identification. |
| XAPP | paper_search arXiv, `(ti:xApp OR abs:xApp OR abs:rApp) AND (abs:"extended reality" OR abs:"virtual reality" OR abs:"edge inference" OR abs:"video streaming") AND submittedDate:[202301010000 TO 202612082359]`, limit 20 | 5 | 3 retained (PCC-GAI, VR xApp, empirical multi-user VR slicing). |
| L4 | paper_search Unpaywall DOI `10.1109/MCOM.006.2300800` | 0 | Returned zero. Author publication page and DBLP metadata checked. |
| WEB | Web search targeted titles and releases, as listed below | 11 | 7 kept including three positive local/publication cross-checks (EdgeWarp, Zipper and EdgeRIC), 1 duplicate and 3 exclusions. |
| **Total** | Distinct title count after normalization | **111 / 108** | **23** retained overall, including local-only SMEC and ARMA. |

90 distinct titles remain if the incorrect citation seed (FZ) and failed EdgeWarp title lookup (CR) are excluded. This count still exceeds the brief minimum.

## Web query and source check batches

Web searches had no separate date filter unless a release/year was part of the string. Discovery records carried into the formal screen are tagged WEB. Other responses checked a named paper, title, DOI, artifact or specification and do not create a second screen record.

| Batch | Strings checked | Counted screen or outcome |
|---|---|---|
| W1 | `3GPP TS 23.501 5.7.7 PDU Set delay budget integrated handling Rel 18 L4S 5.37.3.2 5.37.5 Rel 19 3GPP 38.321 delay status reporting clause jitter 38.300`; `open access 5G XR Split Rendering with L4S Son Sanchez Hellge PDF 10.1109 MCOM 2300800 ORAN XR xApp Frame Aware EdgeRIC`; `Zipper Realizing Application Requirements in Radio Access Networks Balasingam nsdi24 EdgeWarp MobiCom 2025 DOI Mobility XR RAN handover` | Recovered exact EdgeWarp and Zipper records; primary specs cited by clause. |
| W2 | `"Split Rendering with L4S Over 5G" Fraunhofer publica pdf Son Sanchez`; `"Warping the Edge" EdgeWarp 15.4 pdf nsg LUMS SEC Ahmad 2025`; `Near Real-Time Data-Driven Control Virtual Reality Traffic Open Radio Access Network VR O-RAN rApp dataset QoE O-RAN slicing extended reality`; `3GPP Rel 19 XR enhanced PDU set discard low importance PDCP 38.323 Rel-18 DSR TS 38.321 5.4.12 jitter dynamic XR 38.300 16.15` | Cross-checked exact papers and section revisions. Used newer R19 38.300 V19.4.0 and local R18 clauses. |
| W3 | `site:usenix.org QCON NSDI 26 PDF 5G streaming`; `arxiv 2311.08969 PDU set scheduling algorithm XR 2402.04454 Vidar Wan doi year 2505.22123 adaptive remote rendering publication`; `Near Real-Time Data-Driven Adaptive RAN Slicing of VR Traffic in ORAN Casparsen pdf doi 11007140`; `L4S XR 5G real testbed public 5G L4S measurements bufferbloat L4S XR streaming open source 2025 2026` | QCON, adaptive VR slice extension and two L4S studies retained. L4S overview excluded as redundant. |
| W4 | Exact-title DOI lookups for Paymard PDU-set scheduler, González Morín XR dataset, Gapeyenko NR XR, and Wan/Jamieson gaming telemetry | ICC and TMC records identified; real Access DOI resolved, replacing the OA template DOI; no peer-reviewed record verified for Wan. |
| W5 | `Telesa Wan Jamieson Mobile Cloud Gaming SIGCOMM 2024 NG Scope 5G DOI`; `Performance Evaluation of L4S in XR Scenarios 2025 IFIP DOI`; `Leveraging 5G Physical Layer Monitoring for Adaptive Remote Rendering Yeregui DOI venue 2505.22123`; `Real-time Extended Reality Video Transmission Optimization Based on Frame-priority Scheduling Pan DOI IEEE` | IFIP record has no DOI, Pan version appears at IEEE FCN 2023; two adjacent articles logged as exclusions without a matched cutover comparison. |
| W6 | Exact-title DOI for Paymard joint XR/eMBB and Ko EdgeRIC, González Morín dataset supplement, SMEC open artifact plus RFC 9331/9332 and author repositories | Corrected joint XR/eMBB venue to IEEE VTC Spring, verified USENIX EdgeRIC and cited dataset/standards source. |
| W7 | Exact-title and DOI searches for Son's two articles, Dutta EPON-MAC, OpenRAN Gym DOI, TARMM venue, S2-12 GLOBECOM DOI, and Casparsen physical layer/video context; browser opens for QCON, SMEC, TARMM artifact | Recovered QCON and OpenRAN source URLs. Local evidence supplies SMEC dataset snapshot. See PAYWALLED.md for retrieval limits. |

## Download and extraction notes

`curl -fLsS --max-time 30` with approved publisher, author repository, ETSI and arXiv URLs; `pdftotext -layout` checked each downloaded PDF and extracted local evidence. The first batch staged to another mount and rename hit EXDEV. Moving the completed staged files into the PDF folder and writing later downloads to a same-directory temporary file recovered the batch. One local glob initially matched a `.txt` as a PDF, then only PDF files were passed to Poppler. One local PDF produced an embedded-font warning; extracted text was usable. The shorter institutional URL for S2-21 returned 403; the university portal URL succeeded. An absent TS 38.323 V19.2.0 path returned 404; the valid archived V19.0.0 copy was used. The IFIP `/db/conf/` URL recovered S2-23. The Fraunhofer S2-22 full PDF was browser-readable; local attempts timed out (including the alternate Fraunhofer public bitstream route) or received HTTP 418 from an alternate endpoint. S2-10 remained abstract-only. No shopping/registration or author requests were used.

Stopped after the minimum sample had been surpassed, targeted citation follow-up located active path and replica comparators, and primary clause checks resolved release-level interface claims. Paywalled exact matches and mode/clock limitations remain listed explicitly. See [PDF manifest](PDF_MANIFEST.csv) and [validation result](VALIDATION.log).

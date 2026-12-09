**Người thực hiện** Codex (job S1, theo brief do Claude soạn). Tác giả chưa đọc.

# S1 search log

Question (2026-12-08) — Which measured state, route, ready-frame or drain delays remain at a stateful edge cutover, and which controls can move them with bounded overlap?

Screening scope — Stateful continuity during migration, replica switching, or cellular mobility with an explicit edge continuity mechanism. Include adjacent transfer, placement and RAN mechanisms only when they inform a named lever or comparator. Exclude generic offload, static placement, pure radio handover and unrelated continuity unless they supply a specific comparison. Deduplicate using DOI/arXiv plus normalized title and manual version matching. A search hit, a verified evidence row and a PDF are distinct counts.

Order — Windows filenames and index first, WSL named collections and ALL_R2 next, then online keyword and forward queries. Details of the local pass go in LOCAL.md.

## Indexed search

All requests dated 2026-12-08. For the audit denominator, “unique” means distinct DOI or normalized title in returned sequence. The evidence table additionally merges close publication versions and checks the final venue and issue year.

| Key | Tool and query | Filters | Returned / newly unique / newly retained | Notes |
|---|---|---|---|---|
| openalex1 | paper_search.search_openalex · edge computing service migration service continuity container CRIU downtime | 2023-01-01 to 2026-12-08, cap 25 | 25 / 24 / 7 | CRIU, CATS-MUP, SDSM, SRv6, ICC Kubernetes, video analytics and COAT retained. |
| openalex2 | paper_search.search_openalex · edge cloud live migration stateful service handover mobility multi access edge computing | same | 25 / 18 / 2 | EdgeWarp and MOSE newly retained. Many general handover/review results. |
| openalex3 | paper_search.search_openalex · edge service migration state synchronization cloud gaming XR video analytics handover | same | 25 / 24 / 0 | Broad query surfaced reviews, access architectures and generic offload. Switched to precise citations and known-title searches. |
| forward_ums | paper_search.get_citing_papers · 10.1109/GLOBECOM54140.2023.10437519 | max 20, two pages, 40 s | 15 / 15 / 1 | ReSync retained at abstract level. FlexiMigrate, MS2M and FastMig held for outcome/artifact verification. |
| forward_rong | paper_search.get_citing_papers · 10.1109/TMC.2023.3246539 | since 2023-01-01, max 20, two pages, 40 s | 18 / 16 / 2 | CORMO-RAN and KubeDSM retained; ReSync duplicate. Object detection and Wasm/QUIC leads lacked verified full-text results. |
| lookup_csm | paper_search.search_openalex · Seamless Cross-Edge Service Migration for Real-Time Rendering Applications | cap 3 | 3 / 3 / 1 | Exact title matched the publisher; two unrelated results. |
| scholar1 | scholar_search.search_papers · live migration container edge stateful service interruption downtime CRIU Kubernetes | 2023–2026, cap 25 | 0 / 0 / 0 | MCP returned “interactive approval is unavailable in exec mode.” |
| pilot1 | paper_pilot.search_literature · MEC stateful edge application migration downtime service continuity Kubernetes Podman CRIU KubeEdge | newest Crossref, 2023–2026, cap 20 | 0 / 0 / 0 | Same MCP cancellation. OpenAlex and primary-source web fallbacks supplied evidence. |
| oa_csm, oa_resync | paper_search.search_unpaywall · 10.1109/TMC.2023.3331773 and 10.1109/TMC.2026.3716750 | DOI lookup | 0 / 0 / 0 | No OA entries. Official metadata/abstracts were checked separately. |
| **Total** | **6 successful record-producing calls** | | **111 / 100 / 13** | **11 duplicates**, 33 survey/background, 14 off-scope, 13 adjacent without a comparable result, 13 pending evidence, 11 placement/aggregate only, 3 precursor/closely related versions. |

The normalized full screening record is [SCREEN.csv](evidence/SCREEN.csv) (status K, A, E, S, P, O, C, duplicate) with one reason per hit. [screen.py](evidence/screen.py) generates it from source JSON files and checks all retained links against TABLE.csv. The initial raw OpenAlex write exceeded the shell argument limit; the structured results were still available and were saved after dropping long reference lists and duplicate response wrappers. A validation run exposed an empty-identifier match with an unindexed item, which was corrected. The 100 indexed records exclude additional local entries and web lookups. Windows filenames: 530 PDFs across the two bases and 149 lines in the catalog. The ten WSL search paths contain 228 PDFs. These are inventory counts with possible duplicate physical files, not the online screening denominator.

## Targeted web queries and source checks

The following batches were exploratory or looked up a known record. Their ranks can repeat the indexed list. Denominators below count query strings or explicitly named papers without adding duplicates to the 100 indexed screen. No result from a search-summary snippet alone was used for measured claims.

| Batch | web.run queries and navigations | Decision |
|---|---|---|
| W1 (4 queries) | EdgeWarp final PDF and buffered first frame; exact Rong title/PDF; ReSync and MOSE PDFs; edge gaming/XR and OAI/srsRAN/CRIU/Podman/KubeEdge downtime | Found Rong institutional version plus initial EdgeWarp/SRv6 leads. CORMO-RAN found in the radio-related query. |
| W2 (4) | exact MOSE title and CRIU; exact ReSync title/DOI; stateful service segmentation and QUIC migration; cloud gaming/XR game-engine keyframe migration | Verified MOSE and located CSM publisher abstract. ReSync author/issue from IEEE Computer Society. |
| W3 (4) | CSM DOI/PDF/author repository; EdgeWarp final exact title; Containers on the Move/11161983; KubeEdge CRIU checkpoint downtime | Located ICC accepted PDF pages and author EdgeWarp paper link. KubeEdge official upgrade documentation does not give the required measurement. |
| W4 (3 queries, 3 publisher DOI opens) | CSM and 7084/14 ms; robust Podman migration OA; ReSync authors and PDF. DOI opens for CSM, SDSM and CATS-MUP | DOI resolver pages failed in the tool; publisher/secondary repositories recovered bibliographic records. COAT institutional pages readable. |
| W5 (4) | exact He Object-Detection title/PDF; exact Wasm/QUIC title/PDF; Yuanzhe Li CSM author listings; FlexiMigrate/FastMig OA | Established CSM closed classification through DBLP. Object-detection metadata verified; measurement pending. |
| W6 (4 plus source navigation) | Lemmi SRv6 CRIU repository; Chiasserini Design AAM; KubeEdge plus He title; exact SDSM Springer PDF. Checked author listing and SRv6 sections | German National Library SDSM PDF succeeded; Lemmi publisher HTML and sections verified. Missed KubeEdge link remains unresolved. |
| W7 (4 plus click/open) | He 11323197 IEEE; TCP Connection Management Calagna PDF; Gundall DOI/venue; MoDEMS DOI. Followed author EdgeWarp PDF | Final SEC paper obtained; confirmed version mapping and original venue for MoDEMS and Gundall. Yu MedComNet is the narrower COAT precursor. |
| W8 (4) | Falcon stateful reconfiguration dual routing; CloudSkin workshop; IEEE ReSync article; Gundall DOI | Falcon extracted from EdgeWarp §7 bibliography and verified independently, CloudSkin workshop confirmed by project venue. |
| W9 (4 plus DBLP) | ICNP DNS cutover DOI; Lemmi institutional deposit; ReSync/11622883; He paper/11323197 | DNS work a targeted candidate for redirection. Falcon DOI verified. Lemmi open repository identified. |
| W10 (3 plus IEEE opens) | alternate Calagna TNSM OA; Kolodziejczyk bitstream; CATS-MUP exact DOI. Opened IEEE ReSync and He entries | Browser verification for ReSync and He; CATS-MUP publisher abstract confirms testbed and method. |
| W11 (4) | KubeEdge stateful checkpoint metrics; FlexiMigrate downtime DOI; FlexiMigrate/KubeEdge; gaming first-frame/keyframe | Found SHADOW preprint and bare-metal measurements, author FlexiMigrate repository, Sedna KubeEdge issue. No grounded KubeEdge downtime or isolated server encoder restart latency appeared. |

## PDF acquisition

`curl -fLsS` with a time limit fetched public sources. `pdfinfo` checked actual format before finalizing each file, and `pdftotext -layout` provided the targeted evidence view.

- Public PDF successes (8) — Rong from Macquarie institutional repository, EdgeWarp from author page, MOSE and CORMO-RAN from Chalmers, SDSM from Deutsche Nationalbibliothek, Lemmi from MDPI's asset host, Falcon from the co-author's site, and SHADOW from arXiv. These are **8 direct downloads**. Local reuse (7) — UMS, KubeDSM, SMEC, Benke, Gundall, TARMM and Pyrocumulus. The lane folder has 15 verified PDFs after combining both sources.
- Recovery paths — Lemmi direct MDPI 403 and first asset variant 404, plain publisher asset succeeded. Falcon Toronto endpoint 404, author mirror succeeded. A first multi-match EdgeWarp extraction failed at the shell glob, exact final author PDF was extracted. For MOSE an existing successful Chalmers download was used before the arXiv fallback needed to fetch again.
- Unresolved local copies — COAT institutional VoR/AAM 403, IEEE 418, with targeted full-text access via indexed PDF pages. ICC/ZHAW bitstream timed out twice, targeted HTML/PDF pages were legible. CATS-MUP publisher PDF 418, publisher abstract only. FlexiMigrate URL returned HTML instead of a PDF. CSM and ReSync found no legal public full text. See PAYWALLED.md.
- Screening stopping point — coverage above 60 unique online records, forward chaining on two verified works, and targeted checks on each named tool and remaining outcome phase. The reports retain venue, version, read level and open evidence gaps.

## Source-side sensitivity and verification

A separate read-only G3 ingress replay used the already available M10 virtual environment and production manifest. The command, outputs and interpretation are in REPORT.md and TREND.md. The run checks source eligibility with an optimistic ingress bound. No scheduler or field trial was run in S1.

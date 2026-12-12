# Codex brief S3: trends, open challenges, standards and research artifacts for the problem family (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` and `briefs/CODEBOOK.md` first.

Lane folders: scratch and PDFs `~/papers/r2/p3survey/S3/`; report `S3/`. Wall-time budget: about 4 hours.

## One-line question
What does the community currently care about in this problem family (2024–2026), what do surveys and standards name as open, and which datasets, traces, simulators, testbeds and GPU profiles exist to build experiments on?

## Parts
### Part A. Surveys and open challenges
Find surveys, tutorials and magazine overviews from 2023–2026 on: edge video analytics; edge AI inference and serving; mobile AR/XR offloading; split computing; edge LLM/VLM; AI-RAN; network digital twins for edge; DRL for MEC. For each, read the open-challenges or future-directions section at AI-T and list each named challenge with its locator. Code each survey row (venue_type `survey`) with identity columns and the integration columns.

Then merge the named challenges into one list: challenge, how many surveys name it, which ones, and whether any 2024–2026 system in the surveys' own references addresses it.

### Part B. Trend counts
Count, per year 2021–2026, works in the systems and networking venues listed below whose titles match each topic (define the regex or query per topic and give it). Use dblp. This is a rough proxy; say so.
- Venues: SIGCOMM, NSDI, MobiCom, MobiSys, SenSys, CoNEXT, INFOCOM, EuroSys, OSDI, ATC, SEC, HotMobile, HotNets, ToN, JSAC, TMC.
- Topics: video analytics; AR/XR offloading or rendering; edge inference serving; split computing; LLM/VLM at the edge or on devices; AI-RAN or vRAN with GPU; digital twin (network or edge); world model; semantic or task-oriented communication.
Report the table and which topics are rising or falling.

Also list the 2025–2026 workshops and calls for papers in these venues that target this family (for example edge AI, XR networking, AI-RAN, LLM networking), with the listed topics, as a signal of current interest.

### Part C. Standards and industry
At AI-T with section locators:
- 3GPP Release 18–20 items on XR and media (PDU sets, PSDB, discard, delay status reports, L4S), AI/ML for NG-RAN and the air interface, and 6G study items that touch edge compute or AI workloads;
- the AI-RAN Alliance working groups and white papers (AI-for-RAN, AI-and-RAN, AI-on-RAN), and any public measured AI-RAN results (for example GPU-based vRAN running AI workloads);
- O-RAN WG documents that cover edge or AI application control (only if publicly accessible).
For each: what capability it adds, its status (study, specified, deployed), and what it leaves open for edge video or AI workloads.

### Part D. Research artifacts
A table of reusable artifacts, each with link, licence, year, granularity and what it contains:
- uplink and downlink 4G/5G throughput or capacity traces (especially uplink, multi-user, or synchronized with application logs);
- video analytics and AR datasets with accuracy labels used by systems papers;
- edge GPU inference profiles (per-model latency vs batch size or resolution), multi-tenant GPU traces;
- open-source systems from the problem family (code released by systems papers);
- simulators and emulators (Simu5G, ns-3 NR modules, 5G-LENA, Colosseum, OAI/srsRAN-based testbeds, CellReplay-like replay tools, edge serving simulators);
- LLM/VLM serving traces and multimodal benchmarks used for edge studies.

## Questions to answer in `REPORT.md`
1. The five to eight most active directions in 2024–2026, with the trend counts and venue evidence.
2. The open challenges named by at least two surveys, and which ones still have no measured system (from the surveys' references and a quick check).
3. What the standards now provide (signals, QoS features, AI/ML hooks) that published systems do not yet use, with locators.
4. Which artifacts make a realistic multi-user uplink + shared edge GPU experiment possible without new field measurement, and what is missing.

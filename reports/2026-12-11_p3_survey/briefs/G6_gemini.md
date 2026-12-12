# Gemini brief G6: independent expert view of a problem family (11/12/2026)

You work alone, as a senior researcher in mobile systems, wireless networking and edge AI. Nobody else's answer is given to you. Use your own knowledge and read web pages (arXiv, dblp, publisher pages, conference program pages) to check identities. Plain Markdown, English, at most about 2,500 words.

## Problem family
Many devices (cameras, phones, headsets, vehicles, robots) stream video, frames or features over a shared wireless uplink (4G/5G/Wi-Fi, toward 6G) to shared edge compute (GPU or accelerator). Edge models run vision or multimodal inference with a latency or deadline requirement and a quality target (accuracy or QoE). Systems decide stream configuration, frame selection, offloading or split points, radio scheduling, GPU scheduling or batching, placement.

## Answer these
1. **Map.** The main strands of work since 2021 and the 10–15 most important systems or papers (title, venue, year, and a DOI, arXiv ID or official URL you have opened). Mark any identifier you could not open as UNVERIFIED.
2. **What is solved.** Which sub-problems you consider largely solved by known techniques or simple rules (for example a static low configuration, dropping stale frames, earliest-deadline-first with dropping of expired jobs at the GPU, equal or proportional shares). Be specific about the conditions.
3. **What is hard.** Conditions under which simple rules and published systems both do poorly. For each: the physical or algorithmic reason it is hard (what interacts with what, on which time scale), the evidence you know of (with identifiers), and how one would show in an experiment that simple rules fail there.
4. **Current concerns (2024–2026).** What reviewers and program committees at systems and networking venues care about now in this family.
5. **Integration angles.** For each of digital twins, 6G/AI-RAN (GPU shared by RAN processing and AI), LLM/VLM (as workload and as controller), reinforcement learning, and world models: where it adds a real capability to this family, where it is mostly hype, and one example of measured evidence if you know one.
6. **Candidate problems for a long systems paper.** Up to five problems, each with: the setting; what must happen for a new system to matter (load, dynamics, heterogeneity); the simplest escape that might already solve it and how to test that escape first; the realistic parameters and public artifacts one would use; and the main risk.

State your confidence for each claim in brackets (high, medium, low). Do not use the words "novel" or "first".

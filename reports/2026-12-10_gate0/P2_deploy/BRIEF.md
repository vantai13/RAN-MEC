# Lane P2: deployment geometry and group handover (Codex, lookup)

Read `../BRIEF_COMMON.md` first and follow it.

Context, stated neutrally: we consider latency-sensitive edge applications served from edge sites in a 5G network. When a user moves to a cell served by another edge site, the app either stays at the old site (traffic detours between sites, or back to the anchor UPF) or its state migrates over the link between sites. We need sourced parameters for a paper calculation of when staying is good enough and when many users migrating at once would overload the inter-site link.

Find, with locators:
1. **Detour delay** when a user stays served by the old edge site after moving: the added latency of the extra path (inter-site or via the anchor UPF, SSC mode 1 vs 2/3, N9 paths, ULCL or local breakout). Use measurement papers, operator or vendor deployment documents, ETSI MEC or 3GPP documents. Report distances and delays for same-metro and cross-city cases separately.
2. **Link capacity** between edge sites, or from an edge site to the metro or aggregation network, in operator deployments (10/25/100 GbE or other). Include what academic testbeds use (e.g. MOSE uses 1 Gb/s) and label them as testbed values.
3. **Group or burst handover:** how many users hand over between the same pair of cells or edge sites within about 100 ms, and how often.
   - Trains and buses: mobile relays or vehicle-mounted relays (3GPP Rel-18 VMR, mobile IAB), group handover studies, measured handover rates on high-speed rail.
   - Road traffic: vehicle density and spacing on highways, so the number of vehicles crossing a cell border within 100 ms can be computed.
   - Crowds leaving events.
   - Any measured dataset that reports the burstiness of handovers in time.
4. **Edge site size:** users or sessions per edge site, GPUs per site, typical utilization, from operator or measurement sources.

Write `P2_deploy/PARAMS_P2.md`: one table per item with the columns of `BRIEF_COMMON.md`, then a short list of conflicts between sources.

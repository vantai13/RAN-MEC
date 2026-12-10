# Common rules for every lookup lane (Claude, 10/12/2026)

- Work only inside your lane folder. Write nothing elsewhere except PDFs, which go to `~/papers/r2/gate0/<lane>/` (outside Git).
- Check the local library first: `~/papers/r2/**` (PDFs and .txt), and the reports `~/brainstorm_idea/r2/reports/2026-12-09_p3_restart/FACTS.md`, `.../E_premise/REPORT.md`, `.../2026-12-08_p3_loop/S1_migration/TREND.md`, `.../2026-12-08_ranmec_lever/REPORT.md`, `.../2026-12-08_p3_math/M2_params/params.yaml`. Then search the web and scholarly APIs.
- Legal sources only: publisher OA, arXiv, author pages, standards bodies (3GPP portal, ETSI), operator white papers. Never Sci-Hub, LibGen, Anna's Archive or mirrors. Do not email anyone. If a key paper is paywalled, list it in `PAYWALLED.md` with DOI.
- Prefer sources from 2021 onward. Older sources only if they are the standard or the origin of a number used today.
- Every number needs: value, unit, exact meaning (one-way or round trip, median or P95, what is included), the condition it was measured in, source (DOI, arXiv ID or URL), locator (section, page, table or figure), a short verbatim quote, and your reading level (metadata / abstract / targeted full text / full text).
- If you cannot confirm something, write "not confirmed" and why. Never guess a number. Never write "novel" or "no one has done".
- Do not compute the gate-0 verdict. Your job is the parameter table only. Do not read any file named GATE0*, CLAUDE_FORECAST* or any other lane's folder.
- Log every search action in `SEARCH_LOG.md` (date, tool, query, results screened, kept, reason) with real counts.
- No personal data (names of the requester, e-mails, IDs, IPs) in any outside request.
- Final message in Vietnamese: what you found, the three most uncertain parameters, and what could not be accessed.

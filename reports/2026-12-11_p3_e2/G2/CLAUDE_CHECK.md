# Claude's check of G2 (11/12/2026, 11:35)

G2 = Gemini 4 Neon xhigh, plan mode, read-only workspace `~/papers/r2/p3e2/G2_ws` (brief `BRIEF.md`). It did not see Claude's forecast or the E2 briefs. The first try produced nothing: a shell command outside the allow list was denied, and headless mode prints nothing in that case. The second try ran with a wider read-only list.

**Checked against code (true):**
- **The retry is placed 8 slots later.** At 30 kHz, `retry_slots = 4000/500 = 8` (`slot.cc:188`, `slot.cc:241`, `slot.cc:415`).
- **Every retry of a full-UL slot lands on the special slot.** In pattern 7DS2U the phases are 0–6 D, 7 S (6 DL and 4 UL symbols) and 8–9 U (`design.py:16`). A TB that fails on phase 8 or 9 is due at phase 6 or 7. The first UL-usable slot at or after that is phase 7 (S).
- **The retry then fails for lack of capacity.** It keeps `re.prbs` and is compared with `caps` of the 4-symbol slot (`slot.cc:140-146`), so it is dropped. Nearly every UL HARQ error therefore becomes a lost PDU, and the frame is lost.

**Not checked by Claude yet** (for review R6 and the stage report):
- shared UL/DL MCS;
- SR→BSR timing without a DCI slot;
- bytes of a dead frame still being sent;
- GPU trace wrap;
- XR and gaming using AR YOLO service times;
- the R1 streak null (i.i.d. expectation of about 335 frames).

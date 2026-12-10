# Lane C: gate-0 evidence for "tell the real-time video sender about handovers" (Codex, lookup)

Read `../BRIEF_COMMON.md` first and follow it.

Context, stated neutrally: a real-time video sender (WebRTC or similar) on a phone or vehicle sees a radio handover as a short outage followed by a delay spike. One hypothesis is that its congestion controller reads this as congestion, cuts the bitrate and recovers slowly, so quality stays low for seconds after each handover. A possible fix is to tell the sender that a handover is coming or happened. Before any design we need evidence that the harm exists and that no cheap fix already removes it.

Find, with locators:
1. **Handover interruption and frequency** in commercial 5G (SA and NSA) and LTE, from recent measurement papers: user-plane interruption in ms (median, P95), handovers per minute or per km when driving, on trains, walking.
2. **Measured effect on real-time video:** studies that measured WebRTC, Zoom, Teams, cloud gaming or similar over cellular while moving, and report what happens around handovers (bitrate drop, recovery time, freezes, frame rate). Report numbers with locators. Also emulation studies that replay outages into GCC or other RTC controllers (SCReAM, NADA, L4S-based) and report bitrate drop and recovery time.
3. **How the controllers react by design:** the GCC description (IETF draft and papers) for what happens after a delay spike or a burst after an outage; whether trendline/overuse logic ignores single spikes; probing and recovery speed.
4. **Prior fixes:** handover-aware or mobility-aware rate adaptation or congestion control for real-time video (2020–2026), including ones that use device-side signals (Android or iOS telephony APIs, modem diagnostics), network hints (MEC RNIS, O-RAN, L4S marking, explicit signals) or cross-layer designs. For each: setting, signal used, gain reported, locator.
5. **Device-side signals:** whether Android or iOS apps can see a cell change or handover, through which API, and with what delay.

Write `C_screen/PARAMS_C.md` (items 1–3, 5) and `C_screen/PRIOR_C.md` (item 4), each as tables with the columns of `BRIEF_COMMON.md`, then a short list of conflicts and gaps.

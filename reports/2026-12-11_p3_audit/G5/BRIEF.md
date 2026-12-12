# Gemini brief G5: is the impact of this research only in congestion or faults? (11/12/2026)

You work alone as an independent reviewer in mobile networking and edge computing. The files in `in/` (Vietnamese) are the stage index and six stage reports of a research project in the RAN–MEC zone (interactive edge applications over 4G/5G to an edge GPU; cutovers, handovers, transients). Since 07/12/2026 about 30 stages ran; almost all ended below their benefit threshold or turned out to be artifacts.

The author's claim (own words, Vietnamese): "các bài toán tôi thấy chỉ có ảnh hưởng thật sự ở trường hợp nghẽn, hay có vấn đề các thứ, chớ bình thường thì chả cần hệ làm gì" — in every problem so far, real impact appeared only under congestion or when something went wrong; in normal conditions no system is needed.

Answer, citing the file and section for every statement about the project, and sources (section or figure) or "unchecked" for outside facts:
1. Does the evidence in these reports support the claim, partly support it, or contradict it? Give the stages that support it, the ones that contradict it, and the ones that cannot tell (and why).
2. Where exactly does the effect live: near load/capacity ≈ 1 with fluctuation, sustained overload, faults (outage, handover, weak signal), or artifacts? When a simple escape (lower bitrate, drop stale frames, over-provisioning, waiting) removes the effect, say so.
3. How often do such congested or faulty conditions occur in real cellular and edge deployments? Give numbers with sources (2021–2026 first), or "unchecked".
4. If the next experiments should focus on congestion and faults, how should the data and scenarios be designed so that the results are both real (sourced operating points, real traces) and not trivially solved by a simple escape? Give at most four concrete scenario definitions, each with its operating point, the data that would drive it, and what result would show that no system is needed there.

Plain Markdown, English, at most about 1,300 words.

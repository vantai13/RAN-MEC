# Claude forecast on the author's claim (locked 11/12/2026 before the audit lanes start; AI forecast, not the author's)
Author's claim (11/12, own words): "các bài toán tôi thấy chỉ có ảnh hưởng thật sự ở trường hợp nghẽn, hay có vấn đề các thứ, chớ bình thường thì chả cần hệ làm gì".
Claude has read the INDEX lines and the reports of the last two days, not every raw file.

| ID | Forecast | Prob. |
|---|---|---|
| AU-F1 | In every Paper 3 stage where a measurable effect (> 0.5 frame per event or > 1 pp late frames) between policies existed, the scenario had load/capacity ≥ 0.8 on some resource (radio or GPU), or a fault/transient (outage, cutover, handover, weak signal), or a simulator artifact | 85% |
| AU-F2 | In scenarios classed as normal (all resources < 0.7 and no fault), every stage shows effects below that threshold | 80% |
| AU-F3 | In at least half of the stages with a congestion/fault effect, a simple escape (lower tier, drop stale frames, fixed bitrate below capacity, waiting) removed most (≥ 70%) of it | 60% |
| AU-F4 | At least two stages owe their largest effect to an artifact (ns-3 PRB waste, HARQ retry on the S slot) or to unsourced extreme parameters | 75% |
| AU-F5 | The audit finds the claim "SUPPORTED" or "PARTLY SUPPORTED", with the refinement that the effect lives near load/capacity ≈ 1 with fluctuation (not in sustained overload, where a simple escape works) | 65% |

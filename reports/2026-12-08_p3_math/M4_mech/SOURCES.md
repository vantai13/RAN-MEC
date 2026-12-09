# M4 · Nguồn đã đối chiếu

**Người phụ trách** Doan Van Tai. Tra cứu có hỗ trợ Codex, 08/12/2026, theo [brief M4](../briefs/M4_mech.md). AI-T là đã đọc đoạn có locator đối chiếu với PDF/text, dữ liệu hoặc mã gốc. Metadata/AI-A dùng để quyết định đọc tiếp. Cột tệp là bản lưu dưới `/home/vantai/papers/r2/p3math/M4/`. Các đoạn trích được diễn giải trong [REPORT.md](REPORT.md).

## Keyframe và nguồn traffic

| ID | Tài liệu, loại, mức đọc | Vị trí và phạm vi dùng | Tệp |
|---|---|---|---|
| K1 | [TR 38.838 v17.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip), 3GPP, AI-T | §§5.1.1–5.1.2.1, Tables 5.1.2.1-1, 5.3.1-1/3, 5.4.1-1/3. GOP, ratio, truncated distribution và workload profiles | `xr838.zip`, `xr838.txt` |
| K2 | [TR 26.926 v18.2.0](https://www.etsi.org/deliver/etsi_tr/126900_126999/126926/18.02.00_60/tr_126926v180200p.pdf), 3GPP, AI-T | §§5.6.4 (S-Trace type, size), 6.4–6.5 (VR2-5), §6.5.3.1, Annex B (cloud gaming). Annex B không gắn nhãn I/P | `xr926.pdf` |
| K3 | [VR2-5 user 0](https://dash.akamaized.net/WAVE/3GPP/XRTraffic/Traces/Candidate/VR2/vr2-5_0.zip), companion 3GPP, AI-T | `vr2-5.encoder[0].json`, `S-Trace_VR2-5[0].csv`; toàn bộ các hàng của riêng S-Trace, gộp `size` theo `frame_index` và `buffer`. Trace mô hình codec, không phải trace handoff | `vr2_index.html`, `vr2-5_0.zip` |
| K4 | [TR 26.928 v18.0.0](https://www.etsi.org/deliver/etsi_tr/126900_126999/126928/18.00.00_60/tr_126928v180000p.pdf), 3GPP, AI-T | Table 6.3-1, §7.7. Profile tổng quát và công việc thu thập trace | `xr928.pdf` |
| K5 | [RFC 6184](https://www.rfc-editor.org/rfc/rfc6184.html#section-8.5), IETF 2011, AI-T | §§8.5.1–8.5.2; IDR decoder refresh và gradual recovery procedures | `rfc6184.txt` |
| K6 | [RFC 5104](https://www.rfc-editor.org/rfc/rfc5104.html#section-4.3.1.2), IETF 2008, AI-T | §4.3.1.2 và §6.1; Full Intra Request, decoder refresh và source switching | `rfc5104.txt` |
| K7 | Sunshine commit `dd2d240ce5d2ef1f01292c0175d55893803add71`, mã nguồn, AI-T | `src/video.cpp` [lần khởi tạo capture L3255–3286](https://github.com/LizardByte/Sunshine/blob/dd2d240ce5d2ef1f01292c0175d55893803add71/src/video.cpp#L3255-L3286), [xử lý IDR L2769–2793](https://github.com/LizardByte/Sunshine/blob/dd2d240ce5d2ef1f01292c0175d55893803add71/src/video.cpp#L2769-L2793), `src/nvenc/nvenc_base.cpp` [nút force-IDR L726–750](https://github.com/LizardByte/Sunshine/blob/dd2d240ce5d2ef1f01292c0175d55893803add71/src/nvenc/nvenc_base.cpp#L726-L750) | `sun_video.cpp`, `sun_nvenc.cpp` |
| K8 | [x264 commit c24e06c](https://github.com/mirror/x264/blob/c24e06c2e184345ceb33eb20a15d1024d9fd3497/encoder/slicetype.c#L1826-L1847), mã nguồn, AI-T | `encoder/slicetype.c` L1826–1847; cold start và intra refresh | `x264_slicetype.c` |
| K9 | [Chiariotti et al., IEEE TMC, DOI 10.1109/TMC.2023.3282689](https://doi.org/10.1109/TMC.2023.3282689), peer-reviewed, AI-T | §§III–IV, pp. 3894–3895; H.264 Periodic Intra-Refresh trên testbed, Virus Popper 30 Mbit/s 60 fps | `chiariotti.pdf` |
| K10 | [Casasnovas et al., Computer Communications 226–227, 107919 (2024)](https://repositori-api.upf.edu/api/core/bitstreams/544f3186-1499-4c04-bddd-691a0074a9da/content), peer-reviewed, AI-T | §2.2, Unity WebRTC infinite GOP và intra refresh; §8 phần đánh giá Wi-Fi. Dùng bản tác giả arXiv:2402.00540v2 để đối chiếu | `unity.pdf` |
| K11 | [Carrascosa-Zamacois et al., arXiv:2407.05802v1 (2024)](https://arxiv.org/pdf/2407.05802), bản preprint đã đọc, AI-T | §§II–III-A, Fig. 2; mô hình tải Wi-Fi MLO dựa trên capture, không có nhãn I/P trên profile được mô tả | `mlo.pdf` |
| K12 | [IEEE 802.11-24/0130r0, Aldana et al. (2024)](https://mentor.ieee.org/802.11/dcn/24/11-24-0130-00-coex-effect-of-no-lbt-nb-on-802-11-devices-part-2.pdf), đóng góp nhóm, AI-T | Slide 5 Assumptions; profile tải XR cho coexistence | `ieee24-130.pdf` |
| K13 | [Wang et al., Tencent START, NSDI 2026](https://www.usenix.org/system/files/conference/nsdi26/nsdi26spring_wang-jing_prepub.pdf), peer-reviewed, AI-T | §3.4 phụ thuộc P-frame, I-frame recovery; §6.1 phạm vi phép đo production | `cloudgaming.pdf` |

## Đổi đường và Rel-18

| ID | Tiêu chuẩn (AI-T) | Vị trí và phạm vi dùng | Tệp |
|---|---|---|---|
| G1 | [TS 29.281 v18.2.0](https://www.etsi.org/deliver/etsi_ts/129200_129299/129281/18.02.00_60/ts_129281v180200p.pdf) | Table 6.1-1 và §§7.3.2.1, 7.3.2.3. Message 254 và thứ tự trên tunnel | `gtp281.pdf` |
| G2 | [TS 23.501 v18.9.0](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/18.09.00_60/ts_123501v180900p.pdf) | §§5.8.2.9.1–2 End Marker N3/N9; §§5.6.4, 5.6.9 SSC; §5.6.7 AF; Table 5.27.2-1 và §5.37.8.2 timing assistance; §§5.7.7.1–4, 5.37.5 PDU Set; Table 5.7.4-1, 5QI profile | `core501.pdf` |
| G3 | [TS 23.502 v18.9.0](https://www.etsi.org/deliver/etsi_ts/123500_123599/123502/18.09.00_60/ts_123502v180900p.pdf) | §4.2.3.2 bước 6c–10 giữ DL có điều kiện ở UPF; §§4.3.5, 4.3.5.7 đổi PSA/UL CL; §4.3.6 AF; §§4.9.1.2.2–4, 4.9.1.3.3 Xn/N2 handover | `core502.pdf` |
| G4 | [TS 23.548 v18.9.0](https://www.etsi.org/deliver/etsi_ts/123500_123599/123548/18.09.00_60/ts_123548v180900p.pdf) | §§6.3.1, 6.3.3–5; EAS, local PSA, simultaneous connectivity, UL buffering | `edge548.pdf` |
| G5 | [TS 38.300 v18.8.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138300/18.08.00_60/ts_138300v180800p.pdf) | §9.2.3.2.3 (p. 95), §9.3.3.2 (p. 118) forwarding; §§16.15.2, 16.15.4.2.2 (pp. 217–220) PSIHI và DL discard | `ran300.pdf` |
| G6 | [TS 37.340 v18.3.0](https://www.etsi.org/deliver/etsi_ts/137300_137399/137340/18.03.00_60/ts_137340v180300p.pdf) | §§10.14.3–4, 10.16.2. QoS flow offload, MR-DC, inter-system HO | `mrdc340.pdf` |
| P1 | [TS 38.415 v18.2.0](https://www.etsi.org/deliver/etsi_ts/138400_138499/138415/18.02.00_60/ts_138415v180200p.pdf) | §§6.5.2–6.5.3, pp. 17–20. GTP-U PDU Set Information Container | `pdu38415.pdf` |
| P2 | [TS 38.323 v18.5.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138323/18.05.00_60/ts_138323v180500p.pdf) | §§5.2.1, 5.3, 7.3, pp. 18, 23, 47. SDU arrival, timer expiry, set discard | `pdcp323.pdf` |
| P3 | [TS 38.331 v18.6.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/18.06.00_60/ts_138331v180600p.pdf) | §6.3.2 PDCP-Config ASN.1 và field descriptions, pp. 922–925 | `nr331.pdf` |
| P5 | [TS 26.522 v18.2.0](https://www.etsi.org/deliver/etsi_ts/126500_126599/126522/18.02.00_60/ts_126522v180200p.pdf) | §4.2.6.2.1–5 pp. 12–16. RTP PSI theo loại và phụ thuộc của PDU Set | `xr522.pdf` |
| P4 | [TS 38.322 v18.0.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138322/18.00.00_60/ts_138322v180000p.pdf) | §5.4 p. 21. RLC SDU discard trước khi có segment xuống lớp dưới | `rlc322.pdf` |

## Baseline và mã scheduler

| ID | Tài liệu, loại, mức đọc | Vị trí và phạm vi dùng | Tệp |
|---|---|---|---|
| B1 | [Andrews et al., IEEE Communications Magazine (2001)](https://stolyar.ise.illinois.edu/varchannel_commag.pdf), bài gốc, AI-T | pp. 151–153, Eq. (1), các mục M-LWDF và Controlling Flow Delays | `mlwdf01.pdf` |
| B2 | [Sadiq et al., EURASIP JWCN (2009), DOI 10.1155/2009/510617](https://link.springer.com/content/pdf/10.1155/2009/510617.pdf), bài gốc, AI-T | §4.2.1 Eq. (11), §4.2.2 Eq. (15) p. 8; đã xem bản render để kiểm dấu căn | `sadiq.pdf`, `sadiq_p8.png` |
| B3 | [Basukala et al., AH-ICI (2009)](https://opus.lib.uts.edu.au/bitstream/10453/10894/1/2009000660.pdf), bài triển khai gốc, AI-T | §III Eqs. (2)–(7) (PDF p. 4, gồm trang bìa); M-LWDF và EXP/PF adaptive; đã xem bản render | `basukala.pdf`, `basukala_p4.png` |
| B4 | [Capozzi et al., IEEE Communications Surveys & Tutorials](https://staff.cs.upt.ro/~todinca/Burileanu/DL_PacketSchedLTE_andASurveyCOMST-00100-2011.R2.pdf), survey kỹ thuật, AI-T | pp. 33–34 bản tải, Eqs. (17)–(22); per-RB EXP/PF với PF cho BE | `lte_survey.pdf` |
| B5 | srsRAN Project commit `4bf1543936d062686d64c10724d2f27a9854f065`, mã nguồn, AI-T | `lib/scheduler/policy/scheduler_time_qos.cpp` [L106–260](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/lib/scheduler/policy/scheduler_time_qos.cpp#L106-L260), `include/srsran/scheduler/config/scheduler_expert_config.h` [L53–68](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/include/srsran/scheduler/config/scheduler_expert_config.h#L53-L68), [configs/qos.yml L461–553](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/configs/qos.yml#L461-L553), [PDCP parser L90–136](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/include/srsran/pdcp/pdcp_config.h#L90-L136), [PDCP timer L267–280](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/lib/pdcp/pdcp_entity_tx.cpp#L267-L280) và [discard L1125–1195](https://github.com/srsran/srsRAN_Project/blob/4bf1543936d062686d64c10724d2f27a9854f065/lib/pdcp/pdcp_entity_tx.cpp#L1125-L1195) | `srs_scheduler_time_qos.cpp`, `srs_scheduler_expert_config.h`, `srs_qos.yml`, `srs_pdcp_config.h`, `srs_pdcp_tx.cpp` |
| B6 | OpenAirInterface commit `62a0a27fb4172bf314f7e32a840c1b32b765bc43`, mã nguồn, AI-T | `openair2/LAYER2/NR_MAC_gNB/gNB_scheduler_dlsch.c` [L431–457](https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/62a0a27fb4172bf314f7e32a840c1b32b765bc43/openair2/LAYER2/NR_MAC_gNB/gNB_scheduler_dlsch.c#L431-L457), [L580–589](https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/62a0a27fb4172bf314f7e32a840c1b32b765bc43/openair2/LAYER2/NR_MAC_gNB/gNB_scheduler_dlsch.c#L580-L589), `gNB_scheduler_dlsch_default_policies.c` [L103–224](https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/62a0a27fb4172bf314f7e32a840c1b32b765bc43/openair2/LAYER2/NR_MAC_gNB/gNB_scheduler_dlsch_default_policies.c#L103-L224) | `oai_dlsch.c`, `oai_dl.c` |

## Signaling

| ID | Tài liệu, loại, mức đọc | Vị trí và phạm vi dùng | Tệp |
|---|---|---|---|
| S1 | [ETSI TS 103 982 v14.00](https://www.etsi.org/deliver/etsi_ts/103900_103999/103982/14.00.00_60/ts_103982v140000p.pdf), O-RAN PAS, AI-T | §§5.2, 5.3.2 thang vòng điều khiển near-RT và local E2 Node | `oran.pdf` |
| S2 | [ETSI TS 104 038 v4.1.0](https://www.etsi.org/deliver/etsi_ts/104000_104099/104038/04.01.00_60/ts_104038v040100p.pdf), O-RAN PAS, AI-T | §5.1.1 yêu cầu interface hỗ trợ tối ưu near-real-time | `e2.pdf` |
| S3 | [TS 29.522 v18.11.0](https://www.etsi.org/deliver/etsi_ts/129500_129599/129522/18.11.00_60/ts_129522v181100p.pdf), 3GPP, AI-T | §4.4.7 Traffic Influence API, kết hợp TS 23.501 §5.6.7 và TS 23.502 §4.3.6 | `nef522.pdf` |
| S4 | [FlexApp, IEEE ICC 2023](https://www.eurecom.fr/publication/7230/download/comsys-publi-7230.pdf), peer-reviewed, AI-T | §V-B Table II, Near-RT RIC→xApp. §V-C Fig. 8, control request→ACK qua emulator; các median là đọc xấp xỉ từ hình | `flexapp.pdf`, `flexapp_p6.png` |
| S5 | [EdgeRIC, USENIX NSDI 2024](https://www.usenix.org/system/files/nsdi24-ko.pdf), peer-reviewed, AI-T | §5.1.1/Fig. 5, p. 1320; RTT RT-E2 đồng bộ TTI trên testbed | `edgeric.pdf` |
| S6 | [SMEC, USENIX NSDI 2026](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf), peer-reviewed, AI-T | §§3.3–3.4 Fig. 5, §5.1 Fig. 7, §7.6.1 Fig. 19; đường SR/BSR, probe UE–edge và sai số ước lượng | `smec.pdf` |
| S7 | [Oracle Cloud Native Core NEF Traffic Influence Model B](https://docs.oracle.com/en/industries/communications/cloud-native-core/3.24.2/nef-benchmarking-guide/benchmarking-model-b1.html), benchmark vendor, AI-T | Tables 3-20 và 3-21; API subscription, unsubscription và notification ở tải chỉ định | `oracle-nef.html` |

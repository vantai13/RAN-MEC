# K2 · Nhật ký tìm và kiểm nguồn

Doan Van Tai · 11/12/2026 · Tra cứu và đọc có chọn lọc do Codex theo brief K2.

Câu hỏi đã khóa trước khi trích xuất ở [CHOICES.md](CHOICES.md). Bằng chứng về handover cùng UL và GPU queue có thể thu hẹp hoặc lấp ô của bảng.

## Tái sử dụng trước khi tìm công khai

- K1: 43 mục từ danh mục trong báo cáo E2. Đường p3e2/K1/sources.csv được nêu trong brief không tồn tại. PDF tương ứng còn trong kho K1 read-only.
- G1: 46 mục từ L3_survey_SOURCES.csv và các locator từ L3_survey_TABLE.csv. Gộp DOI hoặc nhan đề/bản arXiv. Hai danh mục có trùng lặp. Loại trường hợp ngoài phạm vi chính như AFR dùng Ethernet/Wi-Fi ở các strata, MOSE chuyển service state, L4SXR dựng nghẽn ở router, LoopTailor tối ưu pipeline render, FarfetchFusion dùng Wi-Fi 802.11ac (§8–9), và CloudAR/AsyncAR quan sát đồng bộ AR ít thông tin về handover. Giữ hệ thống và vài đối chứng có locator trong bảng.
- Manifest raw/reuse.tsv ghi từng PDF sàng lọc được tái sử dụng.

## Khám phá, tra chính danh và OA

Số hit là số mục công cụ trả trong batch, gồm trùng lặp và ngoài phạm vi. Ở web open/find, 1 là trang trả về, 0 là lỗi truy cập. V01–V03 là các lô gộp nhiều phrase search. Web không áp bộ lọc ngày máy chủ, mốc năm được lọc khi sàng. Các lookup PDF/DOI phía dưới còn có URL và mã lỗi.

| id | Loại | Truy vấn hoặc URL | Công cụ và bộ lọc | Trả về | Giữ / lý do |
| --- | --- | --- | --- | --- | --- |
| Q01 | keyword RTC | real time video conferencing cellular 5G handover uplink congestion control | web medium, 2021–2026 lọc tay | 27 | LoLa, Athena, MOSHO, Domino, StreamGuard, Prognos; RFC 8869 làm bằng chứng nhu cầu; bỏ patent/tin. |
| Q02 | keyword offload | mobile augmented reality edge offloading handover mobility live video cellular | web medium, 2021–2026 lọc tay | 31 | Giữ Comp-HO; sàng Look-Ahead Task Offloading, EdgeXAR và các survey; bỏ patent, chuẩn và kiến trúc thiếu đánh giá cellular transient. |
| Q03 | keyword RAN | 5G cellular video real time congestion control RAN telemetry | web medium, 2021–2026 lọc tay | 29 | Octopus, Gandalf, Telesa; BISCAY đọc sàng làm đối chứng transport, thiếu kết quả RTC/offload theo handover; bỏ quảng cáo. |
| Q04 | keyword UL dataset | 4G 5G uplink bandwidth trace dataset mobility handover iperf | web medium, 2021–2026 lọc tay ngoại lệ nguồn dataset gốc | 21 | CapAware/Fjord5G, ULR-MC5G, Raca LTE/5G; bỏ synthetic HetNet, RF sensing và bộ đếm mạng cấp cell quá thô. |
| Q05 | keyword RTC | uplink real-time video wireless handover bitrate congestion control Cellular Vantage Octopus Giraffe PAVE | web short, 2021–2026 lọc tay | 18 | Lithuania, RemoteUAV, RFC 8869; bỏ tài liệu marketing và các kết quả lặp chuẩn. |
| Q06 | keyword offload | edge offloading 5G handover handoff GPU queue multiple users edge mobility TARMM MOSE EdgeWarp | web short, 2021–2026 lọc tay | 20 | TARMM, EdgeWarp, OSHM/PPA; M2HO chuyên TCP và MoDEMS chuyển service chung, chưa thấy frame/GPU cùng handover ở kết quả sàng. |
| Q07 | keyword RAN | real time interactive video mobile handover congestion control Dynamic Pacing Rebera Salsify 5G uplink | web short, 2021–2026 lọc tay | 16 | Octopus; Rebera/Salsify nguồn cũ dùng nếu baseline trực tiếp; loại survey/tiêu chuẩn lặp. |
| Q08 | keyword UL dataset | CellReplay Real-Time Uplink 4G 5G Wheels Remote Piloting uplink traces dataset Lithuania | web short, 2021–2026 lọc tay | 18 | CellReplay, Real-Time Uplink, ULR, Raca; CellularXreal là thống kê KPI timestamp × cell không đủ xác nhận trace 4G/5G per-session, RF ISAC khác mục tiêu. |
| V01 | lookup | Real-Time Uplink Video Streaming dataset Zenodo WebRTC Chmieliauskas / Uplink Video Streaming QoE Chmieliauskas IEEE Access dataset / PAVE Non-Congestive Delay pdf + mở arXiv 2604.24501, 2604.26223, 2402.04454 | web medium, 3 search dùng cụm trích dẫn + 3 open | 21 | Giữ DOI Lithuania/AIEEE và arXiv chính thức; OA PAVE chưa xác nhận. |
| V02 | lookup | Uplink Lithuania 5G uplink dataset Chmieliauskas throughput handover github / Cellular Network Performance on Wheels 2023 DOI Ghoshal / Dynamic Pacing Cellular handover uplink / What Makes 5G Uplink dataset 5G uplink performance measurement | web medium, 4 cụm trích dẫn | 18 | Giữ Wheels/Real-Time Uplink; discard tổng quan wireless và không tìm thấy Dynamic Pacing 4G/5G từ lookup này. |
| V03 | lookup | Handover Interactive video congestion control cellular 2025 2026 cross layer video call cellular / PAVE Handover direct nextg video QCON L4Span / Time-Constrained Service Handoff 5G DOI / Real-time uplink video conferencing cellular 5G TC-RAN Vidaptive DeepCC | web medium, 4 cụm | 22 | Giữ GBR-CC, VAMS metadata, TimeHandoff; loại hit patent/tin. |
| V04 | lookup | "CapAware" "UplinkNet" 5G capacity bandwidth dataset | web short | 11 | CapAware §III–V; kiểm nguồn UplinkNet gốc. |
| V05 | lookup | "LoLa: Low-Latency" video conferencing multiple cellular carriers DOI dataset | web short | 19 | arXiv:2312.12642; LoLa audio đồng tên ngoài phạm vi. |
| V06 | lookup | "5G MEC Computation Handoff" augmented reality "Look-Ahead Task Offloading" 5G | web short | 1 | 0 source; kết quả không cùng tiêu đề. |
| V07 | lookup | "In-Network Content Adaptation" Octopus 5G DOI "Seeing Through the Fog" RAN uplink | web short | 1 | 1 hit GBR-CC có trích Octopus; PDF Octopus và Fog lấy từ Q03. |
| V08 | lookup | "Real-Time Uplink Video Streaming over 4G and 5G" github kaggle dataset chmieliauskas | web short | 17 | IEEE AIEEE và trang tác giả; link archive từ chú thích 5 của bản Access. |
| V09 | lookup | "Dynamic Pacing" handover 5G SIGCOMM cellular | web short | 18 | Kết quả gần nhất về sparse LEO; ngoài phạm vi. |
| V10 | lookup | "UplinkNet" 5g uplink trace github TUM CapAware licence | web short | 18 | Giữ CapAware; kiểm paper và ghi UplinkNet chưa xác nhận artifact gốc độc lập. |
| V11 | lookup | "PAVE: Mitigating Non-Congestive Delay" | web short | 14 | Xác minh tiêu đề và venue; source metadata/abstract. |
| V12 | lookup | "Synchronizing with the Scheduler" "Dual-Loop" 5G Uplink DOI SIGCOMM | web short | 18 | GBR-CC PDF chính chủ và chương trình SIGCOMM. |
| V13 | lookup | "VAMS" "V2V-assisted multipath video streaming" teleoperated driving DOI PDF | web short | 12 | VAMS metadata, kho đại học và publisher để tìm OA. |
| V14 | lookup | "Seeing Through the Fog" "RAN Buffer Effects" real time published 5g | web short | 15 | arXiv v2; DBLP chỉ thấy CoRR. |
| V15 | lookup | "CapAware" "Capacity-Aware Uplink Bandwidth" DOI 5G | web short | 19 | IEEE/TUHH và artifact. |
| V16 | lookup | Converge QoE-driven Multipath Video Conferencing over WebRTC SIGCOMM pdf | web short | 24 | Chương trình và DOI; full PDF chưa xác nhận. |
| V17 | lookup | 10.1109/ACCESS.2025.3554340 dataset mobile uplink github webrtc_aggregated | web short | 18 | Đối chiếu thông tin dataset; grep PDF local để tìm link thực. |
| V18 | lookup | 5G MEC Computation Handoff for Mobile Augmented Reality Zhou DOI journal 2023 | web short | 22 | Aalto và arXiv; MetaCom 2024 là bản xuất bản. |
| V19 | lookup | Athena Seeing and Mitigating Wireless Impact on Video Conferencing DOI Dynamic Pacing cellular 5G Fezeu | web short | 18 | DOI và PDF HotNets, không GHÉP với Domino. |
| V20 | lookup | "Pendulum: Network-Compute Joint Scheduling" 2026 DOI PDF | web short | 18 | PDF tác giả và hồ sơ SNU. |
| V21 | lookup | "Converge" "QoE-driven Multipath" pdf Sathyanarayana download | web short | 19 | Lặp metadata, không thêm PDF OA. |
| V22 | lookup | "Real-Time Uplink" "RTstreamNRLTE" data | web short | 1 | Lặp bài IEEE Access, không xác nhận giấy phép archive. |
| V23 | lookup | "PAVE" "Mitigating Non-Congestive Delay" filetype:pdf | web short | 14 | Chỉ thấy metadata/danh mục tác giả. |
| V24 | lookup | "UplinkNet" Arunruangsirilert github 5G dataset trace | web short | 18 | Metadata IEEE VCIP và tham chiếu CapAware; không tìm được archive gốc chính chủ. |
| V25 | lookup | "Pendulum" "115" "Yi" infocom 2026 DOI 59046 | web short | 16 | Không có DOI chính xác từ truy vấn; lấy ở landing SNU, kiểm Crossref. |
| V26 | lookup | Fjord5G dataset uplink license ferry Denizer zenodo | web short | 18 | Giữ DataCite/Zenodo và repo. |
| V27 | lookup | mediatum 1687221 dataset license Remote Piloting aerial vehicles | web short | 18 | Tìm record DOI; kiểm trực tiếp mediaTUM. |
| V28 | lookup | 2020 Raca Beyond Throughput Next Generation 5G Dataset uplink license bit data | web short | 17 | Giữ GitHub ZIP và giấy phép repo; kiểm header các CSV. |
| V29 | lookup | "Warping the Edge" EdgeWarp MobiCom NSDI 2025 Fawad Ahmad DOI | web short | 15 | Đính chính SEC 2025 bằng tác giả và Crossref. |
| V30 | lookup | "VAMS" "V2V-assisted multipath video streaming" Hu 10.1016 | web short | 12 | VAMS; Crossref title xác minh DOI. |
| V31 | lookup | "Converge" "3604822" github paper Sandesh multipath WebRTC | web short | 1 | Không có full text phù hợp. |
| V32 | lookup | "Mowgli" passively learned rate control cellular NSDI 2025 cellular trace | web short | 19 | Giữ PDF kỷ yếu và hồ sơ NSDI. |
| V33 | lookup | "FarfetchFusion" "Fully Mobile Live 3D Telepresence" LTE 5G PDF | web short | 18 | PDF tác giả đã đọc §8–9: kết nối Wi-Fi 802.11ac, loại khỏi bảng cellular. |
| V34 | lookup | "Logan: Loss-Tolerant Live Video Analytics System" LTE 5G PDF | web short | 18 | Metadata; chưa xác nhận cùng biến động cellular + edge queue đúng phạm vi. |
| V35 | lookup | "5G MEC Computation Handoff" "348 ms" ns-3 | web short | 0 | 0 hit; giữ số qua toàn văn arXiv §VI-B. |
| V36 | lookup | "Handover-Aware Conformal Throughput Intervals" dataset uplink 5G | web short | 11 | Mendeley lưu pipeline, không giữ như bộ UL mới; hướng DL là biến đích của bài. |
| M01 | keyword | cellular low latency video conferencing uplink handover congestion control | paper-search: openalex,crossref,semantic, 8/source, lọc 2021–2026 tay | 8 · Semantic Scholar API request failed (rate_limited, HTTP 429): Too many requests. Set SEMANTIC_SCHOLAR_API_KEY for higher limits. | Không giữ; thiên IEEE codec/CC tổng quát hoặc ngoài năm. |
| M02 | author/venue | 5G handover edge offloading | paper-search DBLP, max 20 | 0 | Không có kết quả. |
| M03 | keyword | 5G uplink real-time video handover mobility cellular RAN congestion control | paper-pilot OpenAlex, newest, 2021–2026, không lọc OA, 12 | 12 | Không thêm hệ thống với full text đúng phạm vi; thí nghiệm stroke-unit mô phỏng không phải bằng chứng OTA cho ô trống. |
| A01 | lookup | https://ris.uni-paderborn.de/record/67714 | web open | 0 · Internal Error () / URL https://ris.uni-paderborn.de/record/67714 is not accessible via this tool. | VAMS; web lỗi truy cập, Crossref title khôi phục DOI. |
| A02 | lookup | https://research.aalto.fi/en/publications/5g-mec-computation-handoff-for-mobile-augmented-reality/ | web open | 1 | Giữ DOI và venue MetaCom 2024. |
| A03 | lookup | https://experts.colorado.edu/display/pubid_360080 | web open | 1 | Giữ DOI Converge, không xác nhận PDF. |
| A04 | lookup | https://juheonyi.github.io/publications/ | web open | 1 | Giữ venue PAVE/Pendulum và theo dõi Logan/FarfetchFusion. |
| A05 | lookup | https://github.com/ds-kiel/CapAware | web open | 1 | Giữ artifact, lấy README và tree bằng curl. |
| A06 | lookup | https://www.usenix.org/conference/nsdi25/presentation/ahmad | web open | 0 · Internal Error () / URL https://www.usenix.org/conference/nsdi25/presentation/ahmad is not accessible via this tool. | URL không truy cập; bỏ metadata NSDI sai của K1. |
| A07 | lookup | https://www.rfc-editor.org/rfc/rfc8869.html | web open | 1 | Giữ §1–2 về thí nghiệm cellular. |
| A08 | lookup | https://snu.elsevierpure.com/en/publications/pendulum-network-compute-joint-scheduling-for-efficient-and-accur/ ; find 10.1109 | web find | 1 | Giữ DOI Pendulum. |
| A09 | lookup | https://www.sciencedirect.com/science/article/pii/S1389128626008467 ; find 10.1016 | web find | 0 · Internal Error () / URL https://www.sciencedirect.com/science/article/pii/S1389128626008467 is not accessible via this tool. | Publisher lỗi truy cập; giữ Crossref chính thức. |
| A10 | lookup | https://data.europa.eu/data/datasets/10-14459-2022mp1687221?locale=en ; find Licence | web find | 1 · No matching text found for "Licence" | Không tìm từ khóa; dùng rights trực tiếp ở mediaTUM. |
| A11 | lookup | https://www.usenix.org/conference/nsdi25/technical-sessions ; find Warping the Edge | web find | 1 | Không có bằng chứng EdgeWarp NSDI, thấy Mowgli; xác nhận SEC sau. |
| A12 | lookup | https://netstech.org/publications/ ; find Converge | web find | 1 | Tìm metadata Converge, không thấy PDF. |
| A13 | lookup | https://mediatum.ub.tum.de/1687221 ; find license | web find | 0 · Internal Error () / URL https://mediatum.ub.tum.de/1687221 is not accessible via this tool. | Lỗi web; curl thành công, rights CC BY 4.0. |
| A14 | lookup | https://cellularxdataset.github.io/ ; find sampling interval | web find | 1 · No matching text found for "sampling interval" | Không tìm interval; chỉ metadata tóm tắt KPI, không giữ bộ này. |
| U01 | OA | 10.1109/INFOCOM59046.2026.11571323 | Unpaywall MCP limit 1 | 0 | 0 record; PAVE vẫn chỉ abstract. |
| U02 | OA | 10.1145/3603269.3604822 | Unpaywall MCP limit 1 | 0 | 0 record; Converge chỉ abstract. |
| U03 | OA | 10.1109/AIEEE62837.2024.10586711 | Unpaywall MCP limit 1 | 0 | 0 record; dùng paper mở Access 2025. |
| U04 | OA | 10.1109/TMC.2025.3640384 | Unpaywall MCP limit 1 | 0 | 0 record. |
| U05 | OA | 10.1109/CoDIT66093.2025.11321564 | Unpaywall MCP limit 1 | 0 | 0 record. |

## Lấy OA, DOI và giấy phép

Mỗi URL dưới đây trả tối đa một response, trừ Crossref title query đọc tối đa hai record. HTTP 200 có thể chỉ là HTML. Trích xuất kết quả đòi kiểm PDF và locator.

### additional_lookup.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| Pendulum | https://api.crossref.org/works/10.1109/INFOCOM59046.2026.11571217 | 1 response |
| EdgeWarp-author | https://fawadahm.github.io/publications/ | 1 response |
| EdgeWarp-title | https://api.crossref.org/works?query.title=Warping%20the%20Edge%20Enabling%20Instant%20Mobility%20for%20Stateful%20Applications&rows=2 | 1 response |
| VAMS-title | https://api.crossref.org/works?query.title=VAMS%20V2V-assisted%20multipath%20video%20streaming%20for%20teleoperated%20driving&rows=2 | 1 response |
| CellReplay-license | https://raw.githubusercontent.com/williamsentosa95/cellreplay/main/LICENSE | 1 response |
| CellReplay-archive | https://api.github.com/repos/williamsentosa95/cellreplay/contents/traces | 1 response |
| RemoteUAV-mediaTUM | https://mediatum.ub.tum.de/1687221 | 1 response |
| Raca5G-archive | https://raw.githubusercontent.com/acmmmsys/2020-5Gdataset/master/5G-production-dataset.zip | 1 response |
| MatureUL-tree | https://api.github.com/repos/NUWiNS/ifip2024_year_long_5G_uplink_study/git/trees/main?recursive=1 | 1 response |
| Midband-tree | https://api.github.com/repos/SIGCOMM24-5GinMidBands/artifacts/git/trees/main?recursive=1 | 1 response |

### artifact_lookup.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| CellReplay | https://api.github.com/repos/williamsentosa95/cellreplay | 1 response |
| CellReplay-README | https://raw.githubusercontent.com/williamsentosa95/cellreplay/main/README.md | 1 response |
| Domino | https://api.github.com/repos/PrincetonUniversity/Domino-IMC | 1 response |
| Domino-README | https://raw.githubusercontent.com/PrincetonUniversity/Domino-IMC/main/README.md | 1 response |
| Wheels23 | https://api.github.com/repos/NUWiNS/imc2023-cellular-network-performance-on-wheels-data | 1 response |
| Wheels23-README | https://raw.githubusercontent.com/NUWiNS/imc2023-cellular-network-performance-on-wheels-data/main/README.md | 1 response |
| Wheels25 | https://api.github.com/repos/NUWiNS/imc2025-replication-cellular-network-performance-on-wheels-data | 1 response |
| Wheels25-README | https://raw.githubusercontent.com/NUWiNS/imc2025-replication-cellular-network-performance-on-wheels-data/main/README.md | 1 response |
| RemoteUAV | https://api.github.com/repos/hendrikcech/imc22-remote-piloting | 1 response |
| RemoteUAV-README | https://raw.githubusercontent.com/hendrikcech/imc22-remote-piloting/main/README.md | 1 response |
| RealTimeUL | https://tinyurl.com/RTstreamNRLTE | 0 · curl: (28) Failed to connect to drive.google.com port 443 after 4031 ms: Connection timed out |
| MatureUL | https://api.github.com/repos/NUWiNS/ifip2024_year_long_5G_uplink_study | 1 response |
| MatureUL-README | https://raw.githubusercontent.com/NUWiNS/ifip2024_year_long_5G_uplink_study/main/README.md | 1 response |
| Midband | https://api.github.com/repos/SIGCOMM24-5GinMidBands/artifacts | 1 response |
| ULR | https://doi.org/10.21227/xp31-0x80 | 1 response |
| ULR-README | https://api.github.com/repos/csamUMA/5g-multiconnectivity-reliability-evaluation | 1 response |
| CapAware | https://api.github.com/repos/ds-kiel/CapAware | 1 response |
| CapAware-README | https://raw.githubusercontent.com/ds-kiel/CapAware/main/README.md | 1 response |
| CapAware-files | https://api.github.com/repos/ds-kiel/CapAware/contents/data | 1 response |
| Raca4G | https://zenodo.org/api/records/1219679 | 0 · curl: (22) The requested URL returned error: 403 |
| Vivisect | https://api.github.com/repos/SIGCOMM22-5GMobility/artifact | 1 response |
| CellularX | https://cellularxdataset.github.io/ | 1 response |
| PAVE-author | https://juheonyi.github.io/publications/ | 1 response |
| VAMS-author | https://ris.uni-paderborn.de/record/67714 | 0 · curl: (28) Connection timed out after 16000 milliseconds |
| Converge | https://conferences.sigcomm.org/sigcomm/2023/program.html | 1 response |

### doi_lookup.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| SMEC | https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao | 1 response |
| QCON | https://www.usenix.org/conference/nsdi26/presentation/lee | 1 response |
| EdgeWarp | https://arxiv.org/abs/2412.10927v1 | 1 response |
| TARMM | https://arxiv.org/abs/2604.24501v2 | 1 response |
| StreamGuard | https://arxiv.org/abs/2604.26223v4 | 1 response |
| Telesa | https://arxiv.org/abs/2402.04454v2 | 1 response |
| LoLa | https://arxiv.org/abs/2312.12642v1 | 1 response |
| Fog | https://arxiv.org/abs/2507.00337v2 | 1 response |
| CellReplay-paper | https://www.usenix.org/conference/nsdi25/presentation/sentosa | 1 response |
| Rfc8869 | https://www.rfc-editor.org/rfc/rfc8869.txt | 1 response |
| Pendulum-dblp | https://dblp.org/rec/conf/infocom/YiJSLKL26.html | 1 HTTP response · trang thử thách bot; dùng Crossref |
| VAMS-dblp | https://dblp.org/rec/journals/cn/HuWYL26.html | 1 HTTP response · trang thử thách bot; dùng Crossref |
| RemoteUAV-data | https://api.datacite.org/dois/10.14459/2022mp1687221 | 1 response |
| Raca4G-data | https://api.datacite.org/dois/10.5281/zenodo.1219679 | 1 response |
| Fjord5G-data | https://api.datacite.org/dois/10.5281/zenodo.14627352 | 1 response |
| Domino-data | https://api.datacite.org/dois/10.34770/wrnz-fz39 | 1 response |
| Raca5G-tree | https://api.github.com/repos/acmmmsys/2020-5Gdataset/git/trees/master?recursive=1 | 1 response |
| Raca5G-repo | https://api.github.com/repos/acmmmsys/2020-5Gdataset | 1 response |
| Wheels-throughput | https://raw.githubusercontent.com/NUWiNS/imc2023-cellular-network-performance-on-wheels-data/main/throughput_rtt_coverage_ho/README.md | 1 response |
| DualLoop | https://api.crossref.org/works/10.1145/3789240.3829199 | 1 response |
| Teleop5G | https://api.crossref.org/works/10.1109/TON.2026.3686751 | 1 response |
| ARMA | https://api.crossref.org/works/10.1145/3711875.3729139 | 1 response |
| CapAware-paper | https://api.crossref.org/works/10.1109/LCN65610.2025.11146351 | 1 response |
| L4Span | https://api.crossref.org/works/10.1145/3768972 | 1 response |
| TimeHandoff | https://api.crossref.org/works/10.1109/TSC.2022.3208783 | 1 response |
| MecARHandoff | https://api.crossref.org/works/10.1109/MetaCom62920.2024.00032 | 1 response |
| Octopus | https://api.crossref.org/works/10.1145/3583740.3628438 | 1 response |
| RemoteUAV-paper | https://api.crossref.org/works/10.1145/3517745.3561465 | 1 response |
| Domino-paper | https://api.crossref.org/works/10.1145/3730567.3764434 | 1 response |
| Lithuania | https://api.crossref.org/works/10.1109/ACCESS.2025.3554340 | 1 response |
| Athena | https://api.crossref.org/works/10.1145/3696348.3696889 | 1 response |
| ARISE | https://api.crossref.org/works/10.1145/3643832.3661894 | 1 response |
| Yeregui | https://api.crossref.org/works/10.1109/BMSB65076.2025.11165569 | 1 response |
| Vivisect-paper | https://api.crossref.org/works/10.1145/3544216.3544217 | 1 response |
| RuralUL | https://api.crossref.org/works/10.1109/OJCOMS.2026.3695929 | 1 response |
| MOSHO | https://api.crossref.org/works/10.3390/app12084049 | 1 response |
| PAVE | https://api.crossref.org/works/10.1109/INFOCOM59046.2026.11571323 | 1 response |
| Converge-paper | https://api.crossref.org/works/10.1145/3603269.3604822 | 1 response |
| OffloadMAR | https://api.crossref.org/works/10.1109/TMC.2025.3640384 | 1 response |
| Wrona | https://api.crossref.org/works/10.1109/CoDIT66093.2025.11321564 | 1 response |
| RealTimeUL-paper | https://api.crossref.org/works/10.1109/AIEEE62837.2024.10586711 | 1 response |
| Wheels23-paper | https://api.crossref.org/works/10.1145/3618257.3624814 | 1 response |
| Wheels25-paper | https://api.crossref.org/works/10.1145/3730567.3764486 | 1 response |
| MatureUL-paper | https://api.crossref.org/works/10.1016/j.comcom.2025.108153 | 1 response |
| ULR-paper | https://api.crossref.org/works/10.1109/IEEEDATA.2026.3716938 | 1 response |
| Midband-paper | https://api.crossref.org/works/10.1145/3651890.3672269 | 1 response |

### venue_lookup.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| EdgeRIC | https://www.usenix.org/conference/nsdi24/presentation/ko | 1 response |
| Mowgli | https://www.usenix.org/conference/nsdi25/presentation/agarwal | 1 response |
| Teleop5G-preprint | https://arxiv.org/abs/2507.20438v1 | 1 response |
| EdgeWarp-doi | https://api.crossref.org/works/10.1145/3769102.3770610 | 1 response |
| L4Span-preprint | https://arxiv.org/abs/2510.02682v1 | 1 response |
| MecARHandoff-preprint | https://arxiv.org/abs/2101.00256v2 | 1 response |
| Raca5G-paper | https://api.crossref.org/works/10.1145/3339825.3394938 | 1 response |
| FarfetchFusion-author | https://kyungjin-lee.github.io/projects/farfetchfusion/ | 1 response |

### fetch.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| CapAware | https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/b9d444aa-7510-4a21-be44-fd9f12ccca11/content | 1 PDF · 511892 byte |
| LoLa | https://arxiv.org/pdf/2312.12642 | 1 PDF · 4137123 byte |
| Athena | https://conferences.sigcomm.org/hotnets/2024/papers/hotnets24-258.pdf | 1 PDF · 1183726 byte |
| Vivisect | https://ahmadhassandebugs.github.io/assets/pdf/vivisectingmobility_sigcomm22.pdf | 1 PDF · 1671563 byte |
| Octopus | https://radhikam.web.illinois.edu/octopus.pdf | 1 PDF · 1323963 byte |
| Fog | https://arxiv.org/pdf/2507.00337 | 1 PDF · 4276909 byte |
| BISCAY | https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.15/OASIcs.NINeS.2026.15.pdf | 1 PDF · 2066902 byte |
| TimeHandoff | https://dsg.tuwien.ac.at/~sd/papers/Zeitschriftenartikel_2023_SD_Time.pdf | 1 PDF · 843097 byte |
| MecARHandoff | https://arxiv.org/pdf/2101.00256 | 1 PDF · 6920077 byte |
| LookAheadAR | https://arxiv.org/pdf/2305.19558 | 0 · curl: (28) Operation timed out after 25000 milliseconds with 863285 out of 22734352 bytes received |

### fetch_closest.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| FarfetchFusion | https://kyungjin-lee.github.io/assets/pdfs/FarfetchFusion.pdf | 1 PDF · 8114298 byte |

### fetch_extra.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| DualLoop | https://qiangwu769.github.io/papers/sigcomm26-gbr-cc.pdf | 1 PDF · 3808688 byte |
| Wheels23 | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc23.pdf | 0 · curl: (28) Operation timed out after 25000 milliseconds with 1983893 out of 6726588 bytes received |
| Wheels25 | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc_rep25.pdf | 1 PDF · 3710477 byte |
| MOSHO | https://www.mdpi.com/2076-3417/12/8/4049/pdf | 0 · curl: (22) The requested URL returned error: 403 |

### fetch_follow.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| Pendulum | https://daehyeok.kim/assets/papers/pendulum-infocom26.pdf | 1 PDF · 5784169 byte |
| Converge | https://dl.acm.org/doi/pdf/10.1145/3603269.3604822 | 0 · curl: (22) The requested URL returned error: 403 |
| Wheels23 | https://ranger.uta.edu/~jmeng/pubs/imc23-driving.pdf | 0 · curl: (28) Connection timed out after 25000 milliseconds |
| MOSHO | https://mdpi-res.com/d_attachment/applsci/applsci-12-04049/article_deploy/applsci-12-04049-v2.pdf | 1 PDF · 9350782 byte |

### fetch_last.tsv

| ID | URL | Trả về |
| --- | --- | --- |
| Mowgli | https://www.usenix.org/system/files/nsdi25-agarwal.pdf | 1 PDF · 3932063 byte |

## Hạn chế và điểm dừng

- Semantic Scholar trả HTTP 429. OpenAlex newest M03 trả 12 mục. Các truy vấn OA qua Unpaywall MCP không trả record cho những DOI đã thử. Dùng web, Crossref và kho tác giả khi có.
- PAVE, Converge, VAMS, OffloadMAR, Wrona và bài AIEEE 2024 chưa có OA xác nhận. Bản IEEE Access 2025 cho bằng chứng của bộ Lithuania. Wheels 2023 có hai lần tải PDF timeout. Sàng Wheels 2023 qua README artifact và đối chiếu mô tả với bản lặp 2025. Look-Ahead AR tải PDF quá 25 s. Giữ ứng viên và lỗi trong raw, không suy ra nội dung từ lỗi truy cập.
- Dừng khi đã chạy ngân sách hai lượt khám phá qua bốn nhánh, rồi lookup theo ứng viên để tách testbed radio, testbed MEC và mô phỏng Comp-HO, và để xác minh loại dữ liệu UL/giấy phép. Đây là tập sàng có chủ đích, mức nhớ lại chưa được định lượng.
- Các phản hồi tóm tắt nằm trong raw/discovery, hồ sơ chính thức trong raw/records. Danh mục nguồn ghi từng mức AI-T, AI-A hoặc metadata. Checksum kiểm từ thư mục chứa manifest.

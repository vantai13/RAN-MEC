# S3 · Title-count proxy từ DBLP

Query metadata ngày 11/12/2026 qua [DBLP SPARQL](https://sparql.dblp.org/). Đơn vị là record article/inproceedings với DBLP key duy nhất trong venue và năm được DBLP gán. Một title có thể thỏa nhiều topic. Đây là proxy tiêu đề, không đo số paper đúng problem family hoặc số hệ thống có kết quả thực nghiệm.

DBLP trả 16,060 records. Corpus gồm 14,138 records sau lọc. Có 693 lần khớp chủ đề, 613 records khớp khác nhau, và 74 records khớp từ hai topic trở lên.

| Topic | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| video-analytics | 13 | 23 | 15 | 21 | 34 | 18 |
| xr-offloading | 2 | 3 | 5 | 6 | 10 | 5 |
| edge-inference | 7 | 14 | 24 | 40 | 52 | 65 |
| split-computing | 3 | 0 | 5 | 7 | 12 | 15 |
| edge-llm-vlm | 0 | 0 | 2 | 7 | 23 | 50 |
| ai-ran-gpu | 0 | 0 | 0 | 0 | 1 | 4 |
| network-edge-twin | 0 | 0 | 36 | 13 | 15 | 27 |
| world-model | 0 | 0 | 0 | 0 | 0 | 1 |
| semantic-task-comm | 2 | 4 | 21 | 13 | 35 | 40 |
| Eligible DBLP records | 1612 | 1800 | 1981 | 2794 | 2570 | 3381 |

## Độ phủ venue

| Venue | DBLP stream | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SIGCOMM | conf/sigcomm | 55 | 55 | 71 | 62 | 88 | 180 |
| NSDI | conf/nsdi | 59 | 78 | 96 | 112 | 83 | 150 |
| MobiCom | conf/mobicom | 85 | 111 | 152 | 271 | 77 | 0 |
| MobiSys | conf/mobisys | 50 | 103 | 48 | 50 | 83 | 68 |
| SenSys | conf/sensys | 108 | 167 | 74 | 83 | 109 | 99 |
| CoNEXT | conf/conext | 50 | 28 | 37 | 44 | 64 | 27 |
| INFOCOM | conf/infocom | 251 | 224 | 251 | 256 | 272 | 596 |
| EuroSys | conf/eurosys | 38 | 45 | 54 | 71 | 85 | 138 |
| OSDI | conf/osdi | 31 | 49 | 55 | 53 | 53 | 136 |
| ATC | conf/usenix | 64 | 67 | 65 | 77 | 100 | 0 |
| SEC | conf/ieeesec | 49 | 57 | 36 | 50 | 63 | 0 |
| HotMobile | conf/wmcsa | 34 | 24 | 35 | 21 | 34 | 26 |
| HotNets | conf/hotnets | 31 | 32 | 38 | 44 | 50 | 0 |
| ToN | journals/ton | 204 | 199 | 219 | 364 | 234 | 554 |
| JSAC | journals/jsac | 265 | 242 | 258 | 252 | 291 | 442 |
| TMC | journals/tmc | 238 | 319 | 492 | 984 | 884 | 965 |

Năm 2026 có 0 record từ SPARQL ở MobiCom, HotNets, SEC và stream USENIX ATC. MobiCom và SEC 2026 có chương trình chính thức. ATC 2026 chuyển sang ACM SIGOPS. Các ô 0 ở đây là số thu được, chỉ ra thiếu coverage. CoNEXT có record Proc. ACM Netw./PACMNET được DBLP gán về stream CoNEXT, và có thể thiếu đợt cuối năm. Cùng một năm DBLP có khác biệt giữa online, proceedings và issue. Track workshop/companion chỉ loại được khi DBLP có nhãn tách riêng hoặc có tiền tố trong title. Ví dụ bản ghi Hsu tại INFOCOM được title matcher bắt; đó là demo 2 trang theo repository trường.

[MobiCom 2026](https://www.sigmobile.org/mobicom/2026/) · [SEC 2026](https://acm-ieee-sec.org/2026/) · [ACM SIGOPS ATC 2026](https://atc.sigops.org/2026/) · [HotNets 2026](https://conferences.sigcomm.org/hotnets/2026/index.html) · [Hsu và cộng sự](https://ir.lib.nycu.edu.tw/handle/11536/195550)

Lọc `Article/Inproceedings` trong SPARQL, rồi giữ nhãn main của SIGCOMM, MobiSys, SenSys và INFOCOM; CoNEXT giữ cả CoNEXT Short Papers và hai nhãn tạp chí nêu trên. Những venue khác giữ article/inproceedings của stream, ngoại trừ tiêu đề bắt đầu bằng demo/poster/panel/keynote/welcome from/message from/tutorial/session/opening remarks kèm dấu hai chấm. SEC là Symposium on Edge Computing. ATC dùng stream USENIX 2021–2025. `TREND_MATCHES.csv` lưu từng title match và DBLP URL, `TREND_BY_VENUE.csv` lưu cả ô 0 và mẫu số. Corpus dùng raw `trend_*.json` và hai script trong thư mục scratch.

## So sánh theo độ phủ chung

Giữ 12 venue có bản ghi cả ba năm 2024–2026. Mỗi ô là số khớp và số khớp trên 1.000 records đủ điều kiện trong cùng nhóm venue. Mẫu số: 2024 = 2352, 2025 = 2280, 2026 = 3381.

| Topic | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| video-analytics | 15 (6.38‰) | 31 (13.60‰) | 18 (5.32‰) |
| xr-offloading | 5 (2.13‰) | 8 (3.51‰) | 5 (1.48‰) |
| edge-inference | 34 (14.46‰) | 46 (20.18‰) | 65 (19.23‰) |
| split-computing | 6 (2.55‰) | 9 (3.95‰) | 15 (4.44‰) |
| edge-llm-vlm | 3 (1.28‰) | 15 (6.58‰) | 50 (14.79‰) |
| ai-ran-gpu | 0 (0.00‰) | 1 (0.44‰) | 4 (1.18‰) |
| network-edge-twin | 12 (5.10‰) | 15 (6.58‰) | 27 (7.99‰) |
| world-model | 0 (0.00‰) | 0 (0.00‰) | 1 (0.30‰) |
| semantic-task-comm | 11 (4.68‰) | 35 (15.35‰) | 40 (11.83‰) |

## Venue minh họa theo topic (2024–2026)

| Topic | Title matches | Leading venues | Direct DBLP evidence |
| --- | --- | --- | --- |
| video-analytics | 73 | TMC (31), INFOCOM (10), ToN (7), MobiSys (5) | [EuroSys 2026 · viNPU: Optimizing Vision Transformer Inference on Mobile NPUs.](https://dblp.org/rec/conf/eurosys/LeeKJKPC26) · [INFOCOM 2026 · Hyperion: Low-Latency Ultra-HD Video Analytics via Collaborative Vision Transformer Inference.](https://dblp.org/rec/conf/infocom/JiangZYL26) |
| xr-offloading | 21 | TMC (12), MobiSys (2), ATC (1), ToN (1) | [INFOCOM 2026 · Enabling Edge AI Offloading for XR Devices in Cost-Effective Private 5G Networks.](https://dblp.org/rec/conf/infocom/HsuWZTCL26) · [NSDI 2026 · Stimpack: An Adaptive Rendering Optimization System for Scalable Cloud Gaming.](https://dblp.org/rec/conf/nsdi/HeoWBG26) |
| edge-inference | 157 | TMC (80), INFOCOM (26), MobiSys (11), SEC (9) | [EuroSys 2026 · viNPU: Optimizing Vision Transformer Inference on Mobile NPUs.](https://dblp.org/rec/conf/eurosys/LeeKJKPC26) · [INFOCOM 2026 · A Novel Hat-Shaped Device-Cloud Collaborative Inference Framework for Large Language Models.](https://dblp.org/rec/conf/infocom/XieXXLY26) |
| split-computing | 34 | TMC (22), SEC (3), INFOCOM (3), HotMobile (1) | [INFOCOM 2026 · Loss-robust split VLA inference framework toward real-time cloud-controlled robots: Proof of Concept.](https://dblp.org/rec/conf/infocom/MajimaN26) · [NSDI 2026 · SPLIDT: Partitioned Decision Trees for Scalable Stateful Inference at Line Rate.](https://dblp.org/rec/conf/nsdi/ParvezZBFWGS26) |
| edge-llm-vlm | 80 | INFOCOM (20), TMC (19), MobiCom (9), MobiSys (8) | [EuroSys 2026 · AIMS: Cost-Efficient LLM-Based Agent Deployment in Hybrid Cloud-Edge Environments.](https://dblp.org/rec/conf/eurosys/LiuSCGL26) · [EuroSys 2026 · Scaling LLM Test-Time Compute with Mobile NPU on Smartphones.](https://dblp.org/rec/conf/eurosys/HaoWWHJJCR26) |
| ai-ran-gpu | 5 | INFOCOM (4), SIGCOMM (1) | [INFOCOM 2026 · Conflict Detection in AI-RAN: Efficient Interaction Learning and Autonomous Graph Reconstruction.](https://dblp.org/rec/conf/infocom/SantosZKK26) · [INFOCOM 2026 · Exploratory Study of CPU-GPU Frequency Interactions and Throughput Stability in GPU-Accelerated 5G O-RAN.](https://dblp.org/rec/conf/infocom/ElangoBK26) |
| network-edge-twin | 55 | TMC (31), JSAC (11), INFOCOM (6), ToN (4) | [INFOCOM 2026 · A digital-twin based alert system for guided teleoperated driving under network delays.](https://dblp.org/rec/conf/infocom/NourAKSA26) · [INFOCOM 2026 · DTAS: Adaptive Model Splitting for Dynamic Digital Twin Update with Edge-Cloud Collaboration.](https://dblp.org/rec/conf/infocom/ChenZWY26) |
| world-model | 1 | INFOCOM (1) | [INFOCOM 2026 · Knowledge-Driven Virtual Network Embedding with Dynamic World Model.](https://dblp.org/rec/conf/infocom/SongRSQL26) |
| semantic-task-comm | 88 | TMC (39), JSAC (38), INFOCOM (7), MobiCom (2) | [INFOCOM 2026 · A Mutual Information Entropy-Guided HARQ Framework for Semantic Communications.](https://dblp.org/rec/conf/infocom/GaoMSZWX26) · [INFOCOM 2026 · Beyond Age of Information: Joint Optimization of Sampling, Processing, and Actuation Accuracy in Goal-Oriented Communication.](https://dblp.org/rec/conf/infocom/PomajeSBP26) |

## Regex dùng ở lần chạy

Chuẩn hóa Unicode NFKC, chữ thường, đổi các dash, slash và underscore thành khoảng trắng, rồi chuẩn hóa whitespace. Regex Python chạy trên title đã chuẩn hóa. Không dùng abstract để sửa số đếm. Tiêu đề có thể khớp bởi sản phẩm/ngữ cảnh ngoài phạm vi hẹp. Những bài có hệ thống phù hợp nhưng title không dùng cụm từ bị bỏ bởi proxy.

### video-analytics

```text
\b(?:video|camera|visual|vision|image)\b.*\b(?:analytic\w*|object detection|object tracking|inference)\b|\b(?:analytic\w*|object detection|object tracking|inference)\b.*\b(?:video|camera|visual|vision|image)\b
```

### xr-offloading

```text
\b(?:ar|vr|xr|augmented reality|virtual reality|mixed reality|extended reality|cloud gaming)\b.*\b(?:offload\w*|render\w*|mec|edge|split)\b|\b(?:offload\w*|render\w*|mec|edge|split)\b.*\b(?:ar|vr|xr|augmented reality|virtual reality|mixed reality|extended reality|cloud gaming)\b
```

### edge-inference

```text
\b(?:edge|mec|mobile|on device|device cloud)\b.*\b(?:inference|serving)\b|\b(?:inference|serving)\b.*\b(?:edge|mec|mobile|on device|device cloud)\b
```

### split-computing

```text
\b(?:split (?:computing|inference|execution|dnn|neural network)|partitioned inference|early exit\w*)\b|\b(?:partition\w*|split\w*)\b.*\b(?:dnn|neural network|inference)\b|\b(?:dnn|neural network|inference)\b.*\b(?:partition\w*|split\w*)\b
```

### edge-llm-vlm

```text
\b(?:llms?|vlms?|mllms?|large (?:language|multimodal) models?|vision language models?)\b.*\b(?:edge|mec|mobile|on device|device cloud|handheld|smartphone\w*|embedded)\b|\b(?:edge|mec|mobile|on device|device cloud|handheld|smartphone\w*|embedded)\b.*\b(?:llms?|vlms?|mllms?|large (?:language|multimodal) models?|vision language models?)\b
```

### ai-ran-gpu

```text
\bai (?:for |and |on )?ran\b|\b(?:vran|virtual(?:ized|ised) (?:ran|radio access network\w*)|baseband|o ran|open ran)\b.*\b(?:gpu\w*|accelerator\w*)\b|\b(?:gpu\w*|accelerator\w*)\b.*\b(?:vran|virtual(?:ized|ised) (?:ran|radio access network\w*)|baseband|o ran|open ran)\b
```

### network-edge-twin

```text
\bdigital twin\w*\b.*\b(?:network\w*|wireless|edge|mec|ran|\d+g|communication\w*|telecom\w*)\b|\b(?:network\w*|wireless|edge|mec|ran|\d+g|communication\w*|telecom\w*)\b.*\bdigital twin\w*\b
```

### world-model

```text
\bworld model(?:s|ing|ling)?\b
```

### semantic-task-comm

```text
\b(?:semantic|task oriented|goal oriented)\b(?: \w+){0,3} \bcommunication\w*\b|\bsemantic comm\b
```

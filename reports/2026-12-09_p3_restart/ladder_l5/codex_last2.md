Đã hoàn tất **L5 ReSync-slot** và pilot trên GCP với 7 worker. Ở 5 cell chính, L5 đạt **475/709 frame đúng deadline**, so với **508/709 của L4 EdgeWarp v1**. L5 giảm blocking trung bình từ 35,90 xuống 26,75 ms/HO và chịu thêm freeze checkpoint 25 ms/HO.

L5 dùng hint chung với L4, truyền archive rồi forward và replay input theo FIFO, sau đó drain tại HO. Bộ chấm tính cả hai khoảng gián đoạn. Kích thước frame downlink là proxy cho byte input uplink gây cập nhật state. Train chọn tốc độ replay 10 lần fps ở 7/7 cell, sau khi thử các hệ số 1,5, 3 và 10. [Đặc tả và giả định](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/ARM_L5.md)

### Pilot miền chính

Mỗi cột frame/HO dựa trên 10 handover. W100 có 630 frame, W200 có 709 frame. Các cột chi phí dùng W200. Blocking của hai oracle tính trên 7/10 ca có di trú.

| Arm | W100 frame/HO | W200 đạt / offered | W200 frame/HO | Blocking ms/HO | Freeze sớm ms/HO | Inter-edge MB/HO | Lãng phí MB/HO |
|---|---:|---:|---:|---:|---:|---:|---:|
| L0 | 31,6 | 346/709 | 34,6 | NA | 0 | 3,393 | 0 |
| L1 Cold | 40,7 | 458/709 | 45,8 | 102,80 | 0 | 3,129 | 0 |
| L2 Pre-copy | 42,1 | 472/709 | 47,2 | 145,50 | 0 | 5,195 | 0 |
| L3 MOSE | 41,8 | 469/709 | 46,9 | 118,70 | 0 | 3,833 | 0 |
| L4 EdgeWarp v1 | 45,7 | 508/709 | 50,8 | 35,90 | 0 | 3,121 | 0 |
| **L5 ReSync-slot** | **42,4** | **475/709** | **47,5** | **26,75** | **25,00** | **3,952** | **0** |
| REF | 42,4 | 475/709 | 47,5 | 96,10 | 0 | 6,572 | 0 |
| Oracle copy-based | 47,8 | 528/709 | 52,8 | 30,57 | 0 | 2,715 | 0 |
| Oracle mở rộng | 47,9 | 530/709 | 53,0 | 14,14 | 5,00 | 3,067 | 0 |
| L5-coord, sensitivity | 41,1 | 462/709 | 46,2 | 95,05 | 25,00 | 6,095 | 2,862 |

Ở hai cell sensitivity, L5 đạt **151/161** tại link 10 Gb/s và **128/173** tại radio stress. L4 lần lượt đạt 154/161 và 141/173. L5-coord bắt đầu trước cửa sổ trace tải ở 14/14 ca và hủy attempt ở 13/14 ca, nên kết quả nhánh này phụ thuộc phạm vi trace. [Bảng đủ 7 cell](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/REPORT_L5.md)

**L5 đã tune vượt oracle copy-based ở 1/28 cặp episode và cửa sổ.** Tại CarMap 5,4 MB, seed 88101, W200, L5 đạt **83/87**, oracle copy-based đạt **82/87**, và oracle mở rộng đạt **84/87**. Giữ cùng cặp radio với L5 đã tune, L4 đạt 80/87 và blocking 62 ms. L5 drain xong 1 ms sau HO, trong radio gap 20 ms. Oracle mở rộng bao đủ 24 cấu hình L5 và đạt 3.808/3.808 phép kiểm dominance. [Audit từng episode](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/pilot/audit.json)

`pytest` đạt **96/96**. Rescore khớp **4/4 CSV**, và **26/26 checksum** khớp sau khi chép kết quả về. Outcome L0–L4 và REF khớp bit ở **18.816/18.816 dòng**. So giữa raw laptop và VM, 410 dòng REF có chênh telemetry tối đa 3,55 × 10⁻¹⁵ MB. Trên cùng VM, fingerprint của 9.408 plan legacy cùng dữ liệu nhập và ingress khớp bit. L5 đã tune tốn **0,180 CPU-s/episode** trên 14 episode, còn toàn lưới 24 cấu hình L5 tốn trung bình **2,888 CPU-s/episode pilot**. [Log pipeline](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/pilot/pipeline.log) · [Log test](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/pilot/tests.log)

Khi ghép L_FIX, chuyển trường freeze sớm qua scorer và hàm tính byte đường vòng, rồi đưa đủ 24 plan L5 vào oracle. Diff đã qua dry-run trên v1. Pilot dùng hai seed mỗi cell và chưa xác nhận hiệu ứng trên tải uplink thực. [Mã L5](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/code/p3m/resync_slot.py) · [Raw](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/pilot/replay/raw/) · [Cấu hình](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/pilot/replay/grid.csv) · [Ghi chú merge](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/MERGE.md) · [Diff](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder_l5/merge_l5.patch)
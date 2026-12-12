# Báo cáo điểm yếu v1 · Nhóm 03181

Nguồn: `member_report_v0.md`, `audit_log_r1.csv`, `audit_log_r2.csv`, `audit_report_r1.json`, `audit_report_r2.json`, lịch `schedule.csv` và `schedule_r2.csv`.

> **Trạng thái vòng 2:** L2 đã có snapshot T/K1/K2 và audit rà thay. Chỉ số của HAN là tạm tính cho đến khi xử lý các ca mở và có quyết định về lượt rà thay. Các phần chưa đo giữ trạng thái "chưa đo".

Cách tính mức đạt (RUBRIC): mức đạt = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), giới hạn 0–1. Giữ nguyên, xấu đi hoặc thiếu số so sánh được tính 0. Điểm cải thiện nhóm = 7 × trung bình mức đạt của 4 thành viên.

## Điểm yếu → hành động → kết quả vòng 2

| Thành viên | Điểm yếu (vòng 1) | Hành động vòng 2 | Chỉ số (cùng định nghĩa hai vòng) | Vòng 1 | Mục tiêu | Kết quả vòng 2 | Mức đạt |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| HOA | | | | | | chưa đo | |
| HAN | Giữ hộp ma pre-label trên hàng rào/hàng cây: 12 E6 / 61 hộp `r1_L2_T` | Chiếu từng hộp lên camera trước khi lưu; dùng `R_HEDGE` làm cờ soi lại | Lỗi E6 (T + PL) do K1, K2 ghi / 10 hộp `r_L2_T` | 1,97 (12/61) | ≤ 1,0 | 0,00 tạm tính (0/49) | Chưa chốt |
| PHONG | L3 T còn 5 ca chuyển K1 phân xử trên 87 hộp | Rà camera/LiDAR và ghi quyết định có căn cứ trước khi bàn giao; giữ danh sách ca còn cần K1 phân xử | Số ca tác giả chuyển K1 phân xử / 10 hộp T trên cùng 6 frame L3; chỉ số quá trình, chờ nhóm/Coach chấp nhận | 0,57 (5/87 × 10) | ≤0,25 | chưa đo | |
| HUYEN | L4 vòng 1 có 6 lỗi E5 của tác giả trên 73 hộp theo audit lịch sử; audit hiện hành chưa đủ để chốt lại | Không nhận lượt HAN làm thay là kết quả cá nhân; hoàn thiện kiểm độ phủ ≤50 m và ghi quyết định bằng camera/LiDAR khi có lượt độc lập | Số lỗi E5 tác giả trên 10 hộp L4, cùng định nghĩa và bộ snapshot đã khóa | 0,82 (6/73 × 10; chỉ số lịch sử, chưa xác nhận) | Chốt sau khi có audit vòng 2 hợp lệ | chưa đo | Không tính mức đạt khi chưa có lượt vòng 2 độc lập |

Mức đạt trung bình: chưa tính. Điểm cải thiện nhóm: chưa tính.

## Kết luận có số (3 dòng)

1. QC5 đã có mẫu 60 cuboid (L2 30, L4 30) trong bán kính 50 m và nhật ký 24 frame; cả 60 dòng đang ở trạng thái chờ xác nhận camera/Side/Top/Front.
2. Vòng 2 chưa có lượt độc lập nào xác nhận do HUYEN thực hiện; L2/L4 do HAN làm thay, và còn thiếu 6 snapshot vòng 2 L1/L3.
3. Quyết định QC5 hiện tại là HOLD: chưa đủ kiểm độc lập và chưa có số Gold để đối chiếu.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Mỗi kết luận ghi tử số và mẫu số.

# Báo cáo script kiểm cuboid · nhóm 03181

**Trạng thái 11/12/2026:** đã đo lại vòng 1 theo `audit_log_r1.csv` hiện hành (37 dòng). Chưa có snapshot hoặc audit vòng 2 để đo vòng 2. `checks.py` chỉ gắn cờ cần rà; không tự sửa nhãn.

## Phương pháp

Chạy `scripts/script_eval.py` trên cả tám snapshot `_T` và `_K1` của bốn phần việc, dùng `schedule.csv` và `Data-VF` local. Lượt K1 được đối chiếu với `_T`, lượt K2 với `_K1`; không đo lỗi đã sửa trên snapshot `_K2`. Kết quả đầy đủ ở `script_eval_r1.json` và `flags_eval_r1.csv`.

`checks.py` có 10 hàm `rule_*`; bảy hàm gắn cờ trong bộ snapshot được đo. Bộ kiểm thử `test_checks.py` gồm 15 ca và đã chạy đạt 15/15. Các ngưỡng trong luật là bộ lọc ứng viên, không thay quyết định dựa trên camera và LiDAR.

## Số đo vòng 1

| Chỉ số | Tử số / mẫu số | Kết quả |
| --- | ---: | ---: |
| Audit so được theo ID và snapshot trước sửa | 28 / 37 dòng | 28 dòng; 9 E5 không có hộp ở snapshot trước sửa |
| Recall trên audit so được | 17 / 28 | 60,7% |
| Tỷ lệ cờ khớp audit, **cận dưới** của precision | 17 / 234 cờ duy nhất | 7,3% |

`flags_eval_r1.csv` có 240 dòng theo từng luật, tương ứng 234 cờ duy nhất theo frame, ID và mã lỗi. Một cờ có thể do nhiều luật phát hiện. Audit hiện hành không có L3, L2 K2 hoặc L4 K2; vì vậy cờ không khớp audit **không mặc nhiên là báo nhầm** và các tỷ lệ trên không đo đầy đủ chất lượng gán nhãn của nhóm.

| Luật có gắn cờ | Cờ | Cờ khớp audit | Tỷ lệ khớp tối thiểu |
| --- | ---: | ---: | ---: |
| `R_ASPECT_RATIO` | 6 | 2 | 33,3% |
| `R_CENTER_OFFSET` | 12 | 0 | 0% |
| `R_DAY` | 8 | 0 | 0% |
| `R_HEDGE` | 18 | 5 | 27,8% |
| `R_OCCLUSION` | 171 | 7 | 4,1% |
| `R_PTS` | 3 | 1 | 33,3% |
| `R_SIZE` | 22 | 4 | 18,2% |

`R_DUPLICATE`, `R_POINT_DISTRIBUTION` và `R_EGO` không gắn cờ trên tám snapshot này. Riêng `R_EGO` từng gắn sáu hộp ở pre-label L3 và các hộp đó đã được rà, xóa trước snapshot T; số này không nằm trong phép đo script vòng 1 hiện hành.

## Cổng QC vòng 2

Trước khi sửa L3, task CVAT 50/job 60 có 87 hộp, trùng từng trường với `snapshots/r1_L3_T.csv`. Chạy `checks.py` trên snapshot này cho 44 cờ: 34 E8, 7 E6 và 3 E2. Đây là danh sách cần xem lại, chưa phải 44 lỗi. Sau mỗi lượt vòng 2 thực tế, xuất snapshot, chạy lại `checks.py`, kiểm cờ bằng camera/LiDAR và ghi quyết định xử lý. Chỉ tính `script_eval.py --round 2` khi có snapshot `_T`, `_K1` và audit vòng 2 tương ứng với các lượt đã làm.

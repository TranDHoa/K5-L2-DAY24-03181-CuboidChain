# Báo cáo điểm yếu v0 · Nhóm 03181

Nguồn: `audit_log_r1.csv` (<số> dòng, <số> lỗi tìm thấy sau lượt 3) · `audit_report_r1.json` · lịch `schedule.csv`

Cơ sở so sánh dùng chung cho chỉ số cá nhân: **số lỗi trên 10 hộp** của snapshot trước lượt kiểm (lỗi tác giả tính trên số hộp `r1_L<n>_T.csv`; lỗi bỏ lọt tính trên số hộp `r1_L<n>_K1.csv`). Vòng 2 đo lại trên đúng định nghĩa này.

## Bảng 1 · Mã lỗi × tác giả

Chỉ đếm dòng `nguon_loi = T` (theo `loi_tac_gia` của `audit_report.py`). Lỗi `PL` ghi riêng ở cột cuối.

| Tác giả | Phần việc | Số hộp T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng T | Lỗi / 10 hộp | Lỗi PL còn sót |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HOA | L1 | | | | | | | | | | | | |
| HAN | L2 | | | | | | | | | | | | |
| PHONG | L3 | | | | | | | | | | | | |
| HUYEN | L4 | | | | | | | | | | | | |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

Bỏ lọt: dòng `luot = 3` có `nguon_loi` là T hoặc PL (theo `loi_con_ton_sau_k1`). Gây thêm: dòng `nguon_loi = K1`.

| Người kiểm (K1) | Phần việc | Số hộp K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Bỏ lọt / 10 hộp | Gây thêm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HAN | L1 | | | | | | | | | | | | |
| PHONG | L2 | | | | | | | | | | | | |
| HUYEN | L3 | | | | | | | | | | | | |
| HOA | L4 | | | | | | | | | | | | |

## Mỗi người một điểm yếu, một hành động

Mỗi người tự chọn từ dòng của mình ở Bảng 1 hoặc Bảng 2. Chỉ số và mục tiêu chốt **trước vòng 2**; mục tiêu phải khác số vòng 1.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| HOA | | | | | |
| HAN | Giữ hộp ma của pre-label trên hàng rào/hàng cây: 12 lỗi E6 trên 61 hộp `r1_L2_T` (11 dòng `nguon_loi = PL`, 1 dòng `T`) | Trước khi lưu, chiếu từng hộp lên camera (cam05/cam09) và chỉ giữ hộp có thân xe hoặc người; chạy `R_HEDGE` làm cờ soi lại | Số lỗi E6 trên 10 hộp `r2_L2_T` (E6 do K1, K2 ghi ở lượt 2–3) | 1,97 (12/61) | ≤ 1,0 (giảm 49,2%) |
| PHONG | | | | | |
| HUYEN | | | | | |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| | | | |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Mỗi kết luận ghi tử số và mẫu số.

# Báo cáo điểm yếu v0 · Nhóm 03181

**Trạng thái:** Các bảng dưới là bản lưu theo audit 108 dòng trước khi nhóm rút 71 dòng. Audit hiện hành có **37 dòng**, không có L3 hoặc lượt K2 L4; `audit_report_r1.json` đã được tính lại từ 37 dòng. **Không dùng các bảng lịch sử dưới đây để chốt lỗi cá nhân hoặc đo cải thiện vòng 2.** Dòng HUYEN bên dưới chỉ nêu mốc lịch sử có cảnh báo, chưa phải số liệu đã xác nhận; cập nhật lại sau khi audit đủ căn cứ.

Nguồn của bản lưu: audit và báo cáo trước khi rút dòng · lịch `schedule.csv`

> **Bản lưu lúc 22:55, không hiện hành.** Các số dưới đây từng được tính từ bản audit 108 dòng sau khử trùng và ánh xạ ID L3; mỗi lỗi đếm một lần theo (frame, box_id, mã lỗi). Tại thời điểm lập bản này, L1 và L4 có lượt 2 và 3, L2 chưa có K2 (HUYEN), còn 49 dòng L3 ghi “cần xác minh” (K1 HUYEN, K2 HOA). Sáu hộp K1 thêm ở L4 ngoài 50 m đã được HOA bỏ khỏi nhật ký khi đó; hộp vẫn còn trong snapshot, chờ xử lý ở vòng 2.

Cơ sở so sánh dùng chung cho chỉ số cá nhân: **số lỗi trên 10 hộp** của snapshot trước lượt kiểm (lỗi tác giả tính trên số hộp `r1_L<n>_T.csv`; lỗi bỏ lọt tính trên số hộp `r1_L<n>_K1.csv`). Vòng 2 đo lại trên đúng định nghĩa này.

## Bảng 1 · Mã lỗi × tác giả

Chỉ đếm dòng `nguon_loi = T` (theo `loi_tac_gia` của `audit_report.py`). Lỗi `PL` ghi riêng ở cột cuối.

| Tác giả | Phần việc | Số hộp T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng T | Lỗi / 10 hộp | Lỗi PL còn sót |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HOA | L1 | 97 | 0 | 0 | 4 | 0 | 2 | 1 | 0 | 8 | 15 | 1,55 | 1 |
| HAN | L2 (chờ K2) | 61 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 2 | 4 | 0,66 | 11 |
| PHONG | L3 (chưa xác nhận) | 87 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 8 | 11 | 1,26 | 38 |
| HUYEN | L4 | 73 | 0 | 0 | 5 | 0 | 7 | 0 | 0 | 12 | 24 | 3,29 | 3 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

Bỏ lọt: dòng `luot = 3` có `nguon_loi` là T hoặc PL (theo `loi_con_ton_sau_k1`). Gây thêm: dòng `nguon_loi = K1`.

| Người kiểm (K1) | Phần việc | Số hộp K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Bỏ lọt / 10 hộp | Gây thêm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| HAN | L1 | 95 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 8 | 10 | 1,05 | 0 |
| PHONG | L2 (chờ K2) | 50 | | | | | | | | | | | |
| HUYEN | L3 (chưa xác nhận) | 63 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | 8 | 13 | 2,06 | 0 |
| HOA | L4 | 85 | 0 | 0 | 4 | 0 | 1 | 3 | 0 | 12 | 20 | 2,35 | 1 |

## Mỗi người một điểm yếu, một hành động

Mỗi người tự chọn từ dòng của mình ở Bảng 1 hoặc Bảng 2. Chỉ số và mục tiêu chốt **trước vòng 2**; mục tiêu phải khác số vòng 1.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| HOA | | | | | |
| HAN | Giữ hộp ma của pre-label trên hàng rào/hàng cây: 12 lỗi E6 trên 61 hộp `r1_L2_T` (11 dòng `nguon_loi = PL`, 1 dòng `T`) | Trước khi lưu, chiếu từng hộp lên camera (cam05/cam09) và chỉ giữ hộp có thân xe hoặc người; chạy `R_HEDGE` làm cờ soi lại | Số lỗi E6 trên 10 hộp `r2_L2_T` (E6 do K1, K2 ghi ở lượt 2–3) | 1,97 (12/61) | ≤ 1,0 (giảm 49,2%) |
| PHONG | | | | | |
| HUYEN | L4 có 6 lỗi E5 của tác giả trên 73 hộp theo audit lịch sử; số này chỉ dùng làm mốc tham khảo vì audit hiện hành đã thay đổi | Rà vùng ≤50 m trước khi bàn giao, ưu tiên tìm vật bị bỏ sót bằng camera và LiDAR; ghi riêng mọi ca E5 và ca chờ phân xử | Số lỗi E5 của tác giả trên 10 hộp `r1_L4_T` sau khi audit hiện hành được Coach xác nhận | 0,82 (6/73 × 10; số lịch sử, chưa dùng chốt) | Chốt trước lượt vòng 2 sau khi có audit hợp lệ |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| | | | |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Mỗi kết luận ghi tử số và mẫu số.

# Bàn giao nhiệm vụ HUYEN · Nhóm 03181

Ngày cập nhật: 10/12/2026

## 1. Phần đã có bằng chứng

- HUYEN là tác giả L4 vòng 1 trên 6 frame theo `TEAM.md` và `schedule.csv`.
- Có các snapshot `r0_L4.csv`, `r1_L4_T.csv`, `r1_L4_K1.csv`, `r1_L4_K2.csv`.
- `audit_log_r1.csv` ghi 6 lỗi E5 của tác giả HUYEN ở L4; `audit_report_r1.json` tổng hợp 6 lỗi E5.
- Có snapshot `r1_L2_K2.csv` và `r1_L3_K1.csv`, nhưng hai lượt này chưa được khép bằng audit hiện hành đầy đủ.

## 2. Phần chưa hoàn tất hoặc không thể quy cho HUYEN

- L2 K1 vòng 2: lịch ghi HUYEN, nhưng `session.md` ghi HAN làm thay T/K1/K2.
- L3 K2 vòng 2: chưa có các snapshot `r2_L3_T/K1/K2.csv` hoặc audit vòng 2.
- L4 T vòng 2: lịch ghi HUYEN, nhưng HAN làm thay; không nhận snapshot HAN là output của HUYEN.
- QC5: chưa có mẫu cuboid, nhật ký quét frame hoặc quyết định trước đó.
- Báo cáo cá nhân v1 chưa có kết quả vòng 2 độc lập của HUYEN; chỉ số giữ trạng thái chưa đo.

## 3. Phụ thuộc để tiếp tục

1. Nhóm/Coach xác nhận người thực tế thực hiện QC5.
2. Khóa đủ bộ snapshot v1 của L1-L4; hiện L1 và L3 vòng 2 còn thiếu.
3. Khôi phục và xác nhận audit L2 K2, L3 K1 vòng 1.
4. Coach duyệt các đề xuất trong `cr_form.csv` trước khi tạo `guideline_v1.md`.
5. Sau khi bộ v1 được khóa, lấy mẫu QC5 và quét frame bằng camera/LiDAR thật.

## 4. Nguyên tắc báo cáo

Không gán kết quả của HAN làm thay cho HUYEN. Không dùng snapshot đơn thuần để tuyên bố đã kiểm. Các ca thiếu bằng chứng phải ghi chờ phân xử hoặc chưa đo.

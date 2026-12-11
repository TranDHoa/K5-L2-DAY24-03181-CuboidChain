# Kế hoạch vòng 2 · Hân + Phong

Nhóm 03181 · K5-L2 · Day 24

**Trạng thái:** kịch bản dự phòng nếu Hòa và Huyền xác nhận không tham gia vòng 2; chưa ghi các lượt dự kiến thành công việc đã thực hiện. Tài liệu này chia việc cho Hân và Phong, đồng thời ghi các điểm làm khác quy trình để hồ sơ phản ánh đúng thực tế.

## Ba nguyên tắc

1. **Giữ nguyên `ket-qua/schedule_r2.csv` như lịch gốc.** `labkit` bắt lịch vòng 2 phải giữ tác giả và đổi chỗ K1/K2 so với vòng 1. Bài kiểm tra này chỉ kiểm cấu trúc hồ sơ, không xác nhận các lượt trong lịch đã có người làm.
2. **Ghi người làm thật:**
   - Cột `nguoi_kiem` trong `audit_log_r2.csv` ghi tên người làm thật.
   - Bảng "Làm khác quy trình ở vòng 2" trong `session.md` ghi phần việc và lượt có người làm thay hoặc không có ai làm.
3. **Lượt không có ai làm phải ghi là không thực hiện.** Nếu cần bản CSV kế thừa để công cụ đọc, ghi rõ snapshot nguồn, SHA-256 và trạng thái "kế thừa, chưa kiểm" trong `session.md`; không gọi đó là kết quả của lượt T/K1/K2 mới và không tạo dòng audit cho lượt không có người làm. `audit_report.py` dùng tên K1 trong lịch gốc, nên không dùng số lỗi bỏ lọt mà script gán cho người vắng mặt như chỉ số cá nhân.

## Phân công các lượt trên CVAT

| Phần | Lượt T | Lượt K1 | Lượt K2 |
| --- | --- | --- | --- |
| L1 | Chưa phân công; chỉ có thể kế thừa trạng thái `r1_L1_K2.csv` | PHONG | HAN |
| L2 | HAN | Chưa phân công; chỉ có thể kế thừa trạng thái từ T | PHONG |
| L3 | PHONG | HAN (thay Hòa) | Chưa phân công; chỉ có thể kế thừa trạng thái từ K1 |
| L4 | Chưa phân công; chỉ có thể kế thừa trạng thái `r1_L4_K2.csv` | HAN | PHONG (thay Hòa) |

Theo phương án này, không ai tự kiểm bài của mình. L1 và L4 dự kiến có hai lượt kiểm nhưng chưa có lượt T mới; L2 và L3 dự kiến chỉ có một lượt kiểm. Bốn lượt chưa phân công là ngoại lệ cần nhóm/Coach xác nhận. Tệp kế thừa, nếu tạo để công cụ đọc, chỉ biểu thị trạng thái dữ liệu và không được tính là lượt kiểm đã hoàn tất.

## Thứ tự làm

| Ca | Hân | Phong |
| --- | --- | --- |
| 1 | L2 · T | L3 · T |
| 2 | L4 · K1 | L1 · K1 |
| 3 | L3 · K1, sau khi Phong xong L3 · T | L4 · K2, sau khi Hân xong L4 · K1 |
| 4 | L1 · K2, sau khi Phong xong L1 · K1 | L2 · K2, sau khi Hân xong L2 · T |

Mỗi ca khoảng 30–45 phút. Làm xong lượt nào thì nhắn người kia ngay, gửi kèm ZIP backup, CSV snapshot và SHA-256.

## Việc của từng người

### Hân
- 4 lượt CVAT theo bảng trên.
- Gom audit và snapshot:
  - Tạo `audit_log_r2.csv` từ `templates/audit_log_r2.csv`.
  - Ghi riêng nguồn và SHA-256 của trạng thái kế thừa, nếu cần tệp để công cụ đọc.
  - Đối chiếu trạng thái thực hiện của 12 lượt với các tệp `r2_L<n>_{T,K1,K2}.csv`; tệp có mặt không chứng minh lượt đó đã được làm.
- Ghi bảng "Làm khác quy trình ở vòng 2" trong `session.md`.
- Nghiệm thu QC5 thay Huyền:
  - Lấy mẫu theo hạn ngạch, điền `qc5.csv` và `qc5-frames.csv`.
  - Viết `decision.md`.
- Rà hết cờ còn lại trên `r2_L3_K2.csv`, vì L3 do Phong làm tác giả.
- Chạy `labkit` lần cuối rồi push.

### Phong
- 4 lượt CVAT theo bảng trên.
- Guideline và mã lỗi:
  - Hoàn thiện hồ sơ ĐX-01, ĐX-02 và ĐX-03 để Coach quyết định; Phong không tự ghi mình là người duyệt.
  - Chỉ điền `trang_thai`, `nguoi_duyet` theo quyết định nhận được; chỉ đưa quy tắc đã duyệt vào `guideline_v1.md`. Khi chưa có quyết định, tiếp tục dùng v0.
- Sprint script và cổng QC thay Hòa:
  - Đảm bảo mỗi lượt đều chạy `checks.py`.
  - Chạy `script_eval.py --round 2` để ra `script_eval_r2.json`.
- Rà hết cờ còn lại trên `r2_L2_K2.csv`, vì L2 do Hân làm tác giả.
- Cập nhật chỉ số và số đo vòng 2 trong `member_report_v1.md`.
- Báo coach việc thiếu người và hỏi hạn nộp.

### Hai người làm chung
- **Trước ca 1:**
  - Chốt chỉ số và mục tiêu của Hân và Phong trong `member_report_v1.md` từ số gốc có bằng chứng. Audit hiện hành không có L3 nên chưa thể dùng tỷ lệ lỗi L3 của Phong làm số gốc; nếu chọn chỉ số khác, giữ cùng định nghĩa và đơn vị qua hai vòng.
  - Dòng của Hòa và Huyền ghi "không tham gia vòng 2".
  - Thống nhất guideline v1. Đề xuất nào chưa duyệt thì vòng 2 không áp dụng.
- **Trước khi Hân ký `decision.md`:** Phong đọc lại.

## Cổng QC sau mỗi lượt

Chạy lệnh dưới đây trên snapshot vừa xuất, trước khi chuyền cho người sau:

```bash
python ket-qua/checks.py ket-qua/snapshots/r2_L2_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags_r2_L2_T.csv
```

Mỗi cờ phải xem lại bằng camera và LiDAR, rồi xếp vào một trong ba loại:
- **Sửa:** ghi dòng audit, đặt `co_bi_script_co=co`.
- **Giữ nguyên:** ghi lý do.
- **Không đủ bằng chứng:** chuyển phân xử.

Cờ chưa phải là lỗi, nên không sửa chỉ vì script gắn cờ. Ghi số cờ, số cờ đã xử lý và lý do giữ cờ của mỗi lượt vào `session.md`.

Sau lượt cuối, đo lại toàn bộ:

```bash
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

Nếu K1 L2 không có người thực hiện thì không có audit lượt 2. Nếu mẫu số bằng 0 thì recall hoặc precision ra `null`; giải thích đúng nguyên nhân thiếu lượt kiểm và không coi `null` là bằng chứng chất lượng đạt.

## QC5 và nộp bài

1. Commit và khóa bộ `r2_L*_K2.csv` trước khi lấy mẫu QC5.
2. L2 và L3 chỉ có một lượt kiểm, nên lấy mẫu nhiều hơn ở hai phần này.
3. Trong `decision.md`, ghi rõ các giới hạn:
   - L2 và L3 chỉ có một lượt kiểm.
   - L1 và L4 không có lượt T mới.
   - Audit L2 K2 vòng 1 chưa được Huyền xác nhận.

   Nếu bằng chứng chưa đủ thì quyết định là **Hold**.
4. Chạy `python -m labkit --checkpoint submit`, kiểm tra danh sách tệp sẽ commit rồi push. `labkit` kiểm cấu trúc, không xác nhận các lượt chưa phân công đã được làm. Nếu vẫn thiếu bằng chứng kiểm chéo, báo cáo kết quả là chưa đạt quy trình.

## Cần thống nhất trước khi bắt đầu

- [ ] Đường dẫn Data-VF thật trên máy mỗi người, để thay cho `DUONG_DAN_DATA_VF`.
- [ ] Hạn nộp: hỏi coach hoặc xem LMS.
- [ ] ZIP L2 K2 vòng 1: xin Huyền. Nếu không có thì nhập lại từ `r1_L2_K2.csv`.
- [ ] Ghi chú cho báo cáo: Hòa và Huyền bị tính 0 ở phần cải thiện, nên điểm cải thiện của nhóm tối đa khoảng 3,5/7.

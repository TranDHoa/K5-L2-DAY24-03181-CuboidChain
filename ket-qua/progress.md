# Tiến độ nhóm Day 24 · 03181

**Cập nhật:** 2026-12-11  
**Căn cứ:** nhánh `team/main` tại commit `526d249` và các hồ sơ đang có trong `ket-qua/`.

## Đã có

- Lịch vòng 1 và vòng 2 cho L1–L4; mỗi phần việc có đủ snapshot r0 và ba snapshot vòng 1 T/K1/K2, mỗi snapshot phủ 6 frame.
- Số cuboid trong snapshot vòng 1:

  | Phần việc | T | K1 | K2 |
  | --- | ---: | ---: | ---: |
  | L1 | 97 | 95 | 97 |
  | L2 | 61 | 50 | 49 |
  | L3 | 87 | 63 | 64 |
  | L4 | 73 | 85 | 83 |

- `guideline_v0.md`, `checks.py`, các báo cáo đánh giá script vòng 1 và bản nháp `guideline_v1_draft.md` đã có.
- Nhật ký vòng 1 hiện có 37 dòng: L1 lượt 2: 6, L1 lượt 3: 10, L2 lượt 2: 15, L4 lượt 2: 6.

## Chưa chốt / còn thiếu

- Audit vòng 1 chưa hoàn chỉnh: hiện không có dòng L3 sau lần rút audit; chưa có dòng K2 L2. Việc ghép ID và các ca nghi vấn L2 K2 cũng còn được ghi là cần đối chiếu trong `phong_l2_k2_snapshot_review.md`. Vì vậy chưa dùng các dòng audit hiện có làm số liệu lỗi cuối cùng cho toàn nhóm.
- `guideline_v1_draft.md` chưa được duyệt; chưa có `guideline_v1.md` có hiệu lực.
- `audit_log_r2.csv` mới có header; chưa có snapshot vòng 2 hay kết quả đo cải thiện.
- Các báo cáo script hiện có cần được chạy lại trên audit hiện hành trước khi dùng làm số chính thức.
- Chưa có hồ sơ QC5 (`qc5.csv`, `qc5-frames.csv`, `decision.md`), số liệu Gold (`gold_report.md`) hoặc `present.pdf`.
- Bảng tự ghi nhận trong `TEAM.md` còn trống. Báo cáo repo gần nhất cũng ghi CVAT local 2.74.1, thấp hơn phiên bản tối thiểu 2.83 mà hướng dẫn yêu cầu; cần xác nhận/cập nhật trạng thái môi trường.

## Việc tiếp theo

1. HAN và các reviewer đối chiếu, hoàn tất audit vòng 1 theo đúng snapshot và bảng ánh xạ ID; ghi rõ ca chưa xác minh thay vì suy đoán.
2. HOA/PHONG cập nhật số liệu script theo audit đã chốt; PHONG chỉ chốt guideline v1 sau khi có quyết định duyệt đề xuất.
3. Cả nhóm hoàn tất vòng 2 theo `schedule_r2.csv`, xuất snapshot và ghi audit trước khi đo lại cải thiện.
4. HUYEN điều phối lấy mẫu QC5 từ đúng bộ snapshot sau K2 vòng 2, quét frame, ghi căn cứ và quyết định lô.
5. Hoàn tất báo cáo Gold và 5 slide sau khi Coach công bố kết quả; cập nhật phần tự đánh giá trong `TEAM.md`.

**Lưu ý:** Đây là trạng thái của hồ sơ Git tại commit nêu trên, không xác nhận các thao tác CVAT hoặc trao đổi ngoài repo chưa được ghi lại.

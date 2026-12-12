# Quyết định QC5 · Nhóm 03181

## Trạng thái: HOLD — chưa đủ bằng chứng để nghiệm thu lô

**Đây là quyết định trạng thái hồ sơ dựa trên bằng chứng hiện có, không phải kết quả QC5 hoàn tất.** `qc5.csv` và `qc5-frames.csv` hiện mới ghi các ca mở được trích từ bảng QC của HAN; chưa đạt hạn ngạch tối thiểu 60 cuboid và chưa phải frame sweep đầy đủ. Do đó không thể xác nhận Release hoặc Rework bằng dữ liệu QC5.

## Căn cứ

1. Bộ snapshot vòng 2 chưa đầy đủ: hiện không có `r2_L1_T/K1/K2.csv` và `r2_L3_T/K1/K2.csv`.
2. L2 và L4 vòng 2 có snapshot nhưng `session.md` ghi các lượt do HAN làm thay; L4 chưa có kiểm độc lập.
3. Audit L3 vòng 1 đã bị rút khỏi audit hiện hành; các quyết định của HUYEN ở L3 K1 chưa được khép lại bằng audit.
4. Snapshot L2 K2 vòng 1 có nhưng audit lượt 3 L2 chưa đầy đủ và các ID chưa được đối chiếu hoàn toàn.
5. `qc5.csv` và `qc5-frames.csv` mới là bảng tạm gồm các ca mở, chưa đủ mẫu QC5 tối thiểu, chưa phải frame sweep đầy đủ và chưa có quyết định dựa trên mẫu hoàn chỉnh.
6. Các đề xuất đổi guideline chưa được duyệt; nhóm chưa có `guideline_v1.md` được phê duyệt.

## Điều kiện để xem xét lại

- Hoàn tất hoặc ghi rõ ngoại lệ các lượt L1-L4 vòng 2; không tạo snapshot giả.
- Xác minh người thực hiện và kiểm độc lập cho từng lượt.
- Khóa bộ snapshot K2 v1 và ghi nhận mốc commit/hash.
- Thực hiện lấy mẫu cuboid theo hạn ngạch toàn nhóm và điền `qc5.csv`.
- Quét frame tìm vật bị bỏ sót và điền `qc5-frames.csv`.
- Ghi các ca chờ Coach phân xử, sau đó cập nhật quyết định QC dựa trên kết quả thực.

## Giới hạn

Quyết định HOLD này không thay cho kiểm tra nội dung, không xác nhận số lỗi trong lô và không thay thế phần nghiệm thu QC5 thực địa.

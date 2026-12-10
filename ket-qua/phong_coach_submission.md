# Hồ sơ đề xuất đổi quy tắc · PHONG · nhóm 03181

**Trạng thái:** Hân thống nhất trình Coach ba đề xuất ĐX-01..03, ưu tiên ĐX-02. `cr_form.csv` vẫn ghi cả ba là `cho_duyet`, chưa có người duyệt hoặc nội dung chốt. Nhóm tiếp tục áp dụng `guideline_v0.md` trong thời gian chờ quyết định.

## Đề xuất và căn cứ

| Ưu tiên | Mã · quy tắc | Nội dung đề xuất | Căn cứ đã kiểm |
| --- | --- | --- | --- |
| 1 | ĐX-02 · `R-03181-06` | Trước khi giữ Car pre-label ở vùng camera rõ, xác nhận thân xe trong vùng chiếu và cụm LiDAR thuộc xe ở ít nhất hai view; hộp chỉ ôm cây hoặc xe ego là E6. | R0 L3 có 56 Car pre-label bị loại sau rà 6 frame; `s03f10 #5491` chiếu vào hàng cây. |
| 2 | ĐX-01 · `R-03181-02` | Chỉ giữ Cyclist pre-label khi camera cho thấy người đang lái hoặc ngồi trên xe hai bánh và LiDAR hỗ trợ cụm người/xe; xe đỗ không người lái là E6. | R0 L3 có 57 Cyclist pre-label, 51 hộp bị loại sau rà camera; `s01f32 #5424` là xe đỗ. |
| 3 | ĐX-03 · `R-03181-05` | Khi quét E5, đối chiếu xe thân dài chở khách bằng camera và LiDAR; tạo hộp Bus nếu tâm ≤50 m và hình học đủ rõ. | R0 L3 không có Bus; lượt tác giả thêm #5602 và #5764 trong phạm vi. Bus #64855 ở K1/K2 L3 cách LiDAR 59,91 m, ngoài phạm vi v0. |

Số hộp loại hoặc thêm ở trên là kết quả đối chiếu pre-label và snapshot. Chúng **không biến 49 dòng audit L3 thành lỗi đã xác nhận**: Hân đã tổng hợp 36 dòng K1 và 13 dòng K2 sau khử trùng, còn kết luận từng ca do Huyền và Hoà rà lại. Chi tiết từng đề xuất nằm trong `cr_form.csv`; các ca audit có ý kiến phản hồi của Phong nằm trong `phong_r1_audit_response.md`.

## Nội dung cần Coach quyết định

- Với mỗi mã ĐX-01..03: trạng thái `da_duyet`, `tu_choi` hoặc yêu cầu sửa; Rule ID, câu chữ chốt, người duyệt và thời điểm có hiệu lực.
- ĐX-02: điều kiện “ít nhất hai view” có áp dụng khi vật chỉ hiện ở một camera không; quy tắc này tiếp tục thuộc `R-03181-06` hay cần đặt ở quy tắc xử lý E6.
- ĐX-03: nội dung quét Bus nên nằm ở `R-03181-05` hay quy tắc độ phủ `R-03181-07`. Giới hạn tâm 50 m của v0 giữ nguyên nếu không có quyết định khác.

## Cập nhật sau quyết định

Hân ghi mã được duyệt, người duyệt và câu chữ chốt vào `cr_form.csv`. Phong cập nhật `guideline_v1.md` và changelog theo đúng các mã `da_duyet`; đề xuất còn `cho_duyet` hoặc `tu_choi` không làm thay đổi quy tắc đang áp dụng. Nếu Rule ID hoặc ngưỡng thay đổi, luật kiểm tương ứng cần được đồng bộ trước lượt áp dụng.

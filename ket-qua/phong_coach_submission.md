# Gói trình Coach · đề xuất đổi quy tắc của PHONG

**Trạng thái:** đã chuẩn bị, **chưa gửi Coach**. Hân đồng ý trình cả ba đề xuất, ưu tiên ĐX-02. `cr_form.csv` vẫn ghi cả ba là `cho_duyet`; trong lúc chờ quyết định, nhóm dùng `guideline_v0.md`. Bản `guideline_v1_draft.md` chỉ là tài liệu chuẩn bị, chưa có hiệu lực.

## Nội dung để Phong chuyển Coach

> Nhóm 03181 xin Coach xem ba đề xuất trong `ket-qua/cr_form.csv`, ưu tiên **ĐX-02**. Mong Coach trả lời cho từng mã: `da_duyet` / `tu_choi` / cần sửa, câu chữ chốt, Rule ID áp dụng, người duyệt và thời điểm có hiệu lực. Trước quyết định này nhóm tiếp tục dùng guideline v0.
>
> **ĐX-02 · ưu tiên · R-03181-06:** trước khi giữ Car pre-label ở vùng camera rõ, xác nhận thân xe trong vùng chiếu và cụm điểm LiDAR thuộc thân xe ở ít nhất hai view; nếu chỉ là cây hoặc xe ego thì xóa E6. Bằng chứng rà R0 L3: **56 hộp Car giả đã xóa** trên 6 frame; ví dụ `s03f10 #5491` chiếu vào hàng cây. Xin Coach xác nhận điều kiện “hai view” có phù hợp khi vật chỉ hiện ở một camera và liệu Rule ID nên là R-03181-06 hay quy tắc E6 riêng.
>
> **ĐX-01 · R-03181-02:** trước khi giữ Cyclist pre-label cần thấy người lái/ngồi trên xe hai bánh ở camera và kiểm cụm LiDAR của người/xe; xe đỗ không người lái là E6. Bằng chứng R0 L3: **51/57 Cyclist** bị xóa sau rà camera; ví dụ `s01f32 #5424` là xe đỗ. Xin Coach chốt mức bằng chứng tối thiểu khi thân xe bị che.
>
> **ĐX-03 · R-03181-05:** quét xe thân dài chở khách bằng camera và LiDAR, tạo hộp Bus khi tâm **≤50 m** và đủ hình học; vượt 50 m thì không gán. R0 L3 có **0 Bus**; lượt T đã thêm #5602 và #5764 trong phạm vi. Bus #64855 ở K1/K2 L3 cách LiDAR **59,91 m**, nên không dùng làm E5 của tác giả theo guideline v0. Xin Coach xác nhận ĐX-03 nên đặt ở R-03181-05 hay quy tắc độ phủ R-03181-07.
>
> Các số trên là rà pre-label và snapshot, **không coi 49 dòng audit L3 là 49 lỗi đã xác nhận**. Hân đã tổng hợp 36 dòng K1 và 13 dòng K2 sau khử trùng/ánh xạ ID; Huyền và Hoà đang rà kết luận từng ca.

**Tệp kèm khi gửi:** `ket-qua/cr_form.csv`, `ket-qua/guideline_v0.md`, `ket-qua/guideline_v1_draft.md`; nếu Coach cần xem ca L3 đang tranh luận, thêm `ket-qua/phong_r1_audit_response.md`. Không gửi ZIP CVAT hoặc dữ liệu camera/PCD lên fork Public.

## Sau khi Coach trả lời

1. Ghi nguyên quyết định từng mã, người duyệt và câu chữ chốt. Chỉ đề xuất được ghi `da_duyet` mới vào `guideline_v1.md`; đề xuất `cho_duyet` hoặc `tu_choi` không đổi quy tắc đang áp dụng.
2. Báo Hân mã được duyệt và nội dung chốt để Hân cập nhật `cr_form.csv`; sau đó Phong cập nhật guideline v1 và changelog đúng mã.
3. Nếu Coach đổi Rule ID hoặc ngưỡng, đồng bộ luật kiểm liên quan trước vòng 2; không suy diễn từ lời đồng ý “trình Coach” thành quyết định phê duyệt.

**Tin nhắn ngắn cho Hân lúc này:** “Mình đã chuẩn bị phản hồi audit L3 ở `ket-qua/phong_r1_audit_response.md` và gói trình Coach ở `ket-qua/phong_coach_submission.md`. Bản review nêu các ca E8 có bằng chứng che khuất, E5 cần kiểm hộp 3D và Bus #64855 ngoài 50 m. Mình sẽ báo mã được duyệt cùng câu chữ ngay khi có quyết định Coach; hiện nhóm tiếp tục v0.”

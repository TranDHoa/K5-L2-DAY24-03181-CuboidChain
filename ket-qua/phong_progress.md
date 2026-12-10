# Tiến độ phần việc PHONG · nhóm 03181

## Đã có bằng chứng

- `guideline_v0.md` đã được commit ở `afe46c3`, gồm 7 Rule ID và mã lỗi E1–E8.
- Task CVAT local `DAY24-03181-L3-PHONG`: [task 50](http://localhost:8080/tasks/50), job 60, đúng 6 frame L3. PointPillars tạo 193 Shapes và snapshot gốc `snapshots/r0_L3.csv`.
- Kiểm ảnh camera và LiDAR: xóa 110 hộp pre-label E6 rõ ràng, gồm 51 Cyclist, 55 Car và 4 Pedestrian. Danh sách ID và lý do có thể review trong `phong_e6_review.csv`; log chi tiết và bản sao lưu JSON của CVAT nằm trong `local/phong/` (không commit ảnh hoặc dữ liệu thô).
- Thêm 3 hộp E5, có ID và bằng chứng ở `phong_e5_review.csv`: Bus `5602` ở `s03f57` (cam05/cam09, 925 điểm LiDAR, tâm 25,3 m, đáy -1,72 m so mặt đường -1,71 m); Cyclist `5603` ở `s04f52` (người lái xe máy trên cam03, 60 điểm, đáy -1,88 m so đường -1,90 m); Car `5604` ở `s05f37` (van xanh 204 điểm, tâm 34,89 m, đáy -2,04 m so đường -2,06 m; cửa sổ hành khách xác nhận từ cùng xe ở frame liền kề `s05f45–s05f46`). Đã xác minh CVAT giữ nguyên ID các hộp còn lại. Hiện job có 86 Shapes; `local/phong/l3_after_stage5.csv` chỉ là bản làm việc, **chưa phải snapshot T**.
- `cr_form.csv` có 3 đề xuất ĐX-01..03, đều `cho_duyet`; bằng chứng hiện là kiểm pre-label L3, chưa có audit vòng 1 để xác nhận lỗi lặp lại của nhóm. Không đề xuất nào được áp dụng vào guideline v1.
- Luật ứng viên `scripts/rule_phong_ego.py` gắn cờ E6 khi hộp xe chứa hoặc gần vị trí LiDAR. Trên `r0_L3.csv` luật gắn 6 hộp, từng hộp đã đối chiếu camera và xóa. Trên `r0_L1.csv` luật gắn 6 hộp cần Hòa/Hân kiểm; chưa khẳng định đúng/sai và chưa tính precision/recall chính thức.

## Chưa hoàn tất

- Tác giả L3 còn phải quét đủ 6 frame tìm E5, soát 86 hộp còn lại về tâm/đáy/kích thước/hướng/lớp/che khuất, rồi mới xuất `r1_L3_T.csv`. Có 9 ca cụ thể cần kiểm tiếp trong `phong_pending_review.csv`. Các hộp 5495, 5501 và 5571 bị luật kích thước gắn cờ E3; 5495/5501 có hình người nhưng hộp vượt bề ngang chuẩn, còn 5571 chiếu vào xe công trình bị bụi cây che, cần xác minh hình học/lớp trước khi sửa. Hộp 5521/5552/5580 đã đối chiếu ảnh và xóa do không có vật hợp lệ trong vùng chiếu hộp.
- K1 vòng 1 trên L2 và K2 vòng 1 trên L1 cần snapshot T/K1 và audit từ Hân/Hòa theo lịch. Remote `origin/main` tại `fbf3435` mới có `r0_L1.csv`, chưa có các tệp đó hoặc `audit_log_r1.csv`.
- `guideline_v1.md` chỉ được chốt sau khi đề xuất đổi quy tắc được duyệt; vòng 2, chỉ số cải thiện và slide 3 cần số liệu audit thực. Không tự ghi coach/gold khi chưa được cung cấp.
- CVAT local đang chạy 2.74.1, thấp hơn mốc hỗ trợ 2.83 của repo; REST thao tác trên task 50 hoạt động và đã kiểm số hộp/ID sau ghi, nhưng `check_setup.py` chưa thể báo Sẵn sàng theo yêu cầu lab.

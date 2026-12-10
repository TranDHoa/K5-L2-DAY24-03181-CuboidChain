# Phản hồi kiểm toán L3 vòng 1 · PHONG

**Nguồn đối chiếu:** `snapshots/r1_L3_T.csv` (87 hộp), `r1_L3_K1.csv` (63 hộp), `r1_L3_K2.csv` (64 hộp), `audit_log_r1.csv`, bảng ánh xạ ID, ảnh camera và LiDAR local. Phong ghi nhận bằng chứng và những ca cần người kiểm xác nhận; văn bản này không thay kết luận của Huyền/Hoà hoặc quyết định Coach.

## Kiểm toàn vẹn số liệu

- `audit_log_r1.csv` có **108 dòng không trùng** sau khi Hân bỏ 13 dòng K2 L3 bị lặp; L3 có **49 dòng** (36 K1, 13 K2). Hân xác nhận đã tổng hợp, còn kết luận từng ca do Huyền và Hoà rà lại. Cả 49 dòng L3 vẫn ghi `CẦN XÁC MINH` hoặc `cần xác nhận`; chưa dùng làm số lỗi cá nhân đã chốt.
- Bảng `id_maps/map_r1_L3_K1.csv` và `map_r1_L3_K2.csv` lưu ID của task khôi phục và ID gốc. K1 có 59 hộp dùng lại ID T và bốn ID mới #64802, #64832, #64854, #64855. Chênh lệch 87 → 63 hộp là chênh lệch ròng, **không đồng nghĩa 24 hộp T sai**. Các ca đổi lớp, xóa hoặc thêm cần audit và ảnh, không chỉ khoảng cách giữa tâm hộp.
- `script_eval_r1_v2.json` được tạo trước khi bổ sung audit L3: trường `audit_so_duoc=29` không đại diện cho 108 dòng hiện tại.

## Các kết luận liên quan trực tiếp đến hộp tác giả

| Ca | Bằng chứng đối chiếu | Nhận định của Phong |
| --- | --- | --- |
| E8 K2 của 8 hộp gốc #5494, #5495, #5765, #5602, #5536, #5764, #5603, #5571 (ID task khôi phục lần lượt #64808, #64810, #64813, #64827, #64828, #64829, #64835, #64846) | T và K1 đều có `occluded=1`; K2 đổi thành 0. Cam09 cho thấy van #5765 bị xe phía trước che, bus #5602 bị xe trắng che và bus #5764 bị dải cây che. Cam07 cho thấy #5536 sau lan can; cam05 cho thấy Truck #5571 sau dải cây và thân cây. #5494/#5603 cũng có phần xe sau cây, nhưng mức che cần so lại từng góc. #5495 có người/vật sát bên, chưa đủ chắc để kết luận vật che. | Không thể tự động tính cả 8 dòng E8 là lỗi tác giả. Cần Hòa xác minh từng vật che theo `R-03181-01`; trước mắt giữ trạng thái tranh luận. |
| K1 E3 Truck #5571 (ID task khôi phục #64846) | T cao 2,700 m, chứa 1.582 điểm; đáy −1,305 m so nền ước lượng −1,319 m. K1 cao 3,178 m (+17,71%), chứa 1.784 điểm nhưng đáy −1,727 m so nền ước lượng −1,220 m. Trên cam05, hai hộp có đỉnh gần như nhau; K1 chủ yếu kéo đáy xuống dưới dải cây. | Chưa có bằng chứng hộp T sai kích thước. Cần Side view và nền thật tại xe trước khi chốt E3; nền tự động ở dải cây chỉ là tham khảo. |
| K1 E5 Car #64854, `s05f37` | Tâm cách LiDAR 36,75 m; 31 điểm trong hộp K1. Cam05/cam09 có hình xe trắng nhỏ sau dải cây; R0 từng có #5564 gần đây nhưng tác giả xóa vì hộp cũ chiếu lên cây. | Có khả năng là vật thật bị bỏ sót; cần xác nhận cụm 3D của xe tách khỏi tán cây và đánh giá hộp mới. Chưa chốt E5. |
| K2 E5 Cyclist #64856, `s03f10` | Tâm cách LiDAR 38,02 m; 25 điểm trong hộp K2. Cam03/cam07 có người và xe hai bánh ở vùng chiếu. Hộp K2 cũng ôm cột trắng và sát một người khác. | Ứng viên bỏ sót có cơ sở, nhưng lớp/ranh giới hộp và `occluded=0` cần kiểm lại. Chưa dùng làm số lỗi chính thức. |
| K1 xóa #5425 E6 | Cam07 qua frame liền kề cho thấy người ở cạnh hoặc trên xe hai bánh; 52 điểm trong hộp T, phần dưới bị cây che. | Không thể kết luận là hộp ma chỉ từ việc K1 đã xóa. Cần Huyền nêu vật thay thế hoặc căn cứ xóa. |
| Bus K1/K2 #64855, `s05f37` | Xe buýt thật trên cam03, nhưng tâm (4,249; −59,758) m, cách LiDAR **59,91 m**; T không gán xe ngoài 50 m. | Không tính là E5 của tác giả theo guideline v0. Người kiểm cần bỏ hộp hoặc có quyết định đổi phạm vi được duyệt. |

## Bước Phong có thể làm trước vòng 2

- Điểm cần rèn theo dữ liệu hiện có: quét vật nhỏ và xe sau dải cây ở khoảng 30–50 m. Có **2 ứng viên E5 tác giả** trong audit L3 (#64854 và #64856), trong đó #64856 có bằng chứng ảnh và 25 điểm nhưng hộp chưa sạch; số lỗi chính thức vẫn chưa xác định. Chưa đưa tỷ lệ lỗi cá nhân vào `member_report_v0.md` khi các dòng audit còn ghi cần xác minh.
- Hành động đo được cho L3 vòng 2: quét **6/6 frame** cả vùng không có pre-label; mỗi ứng viên 30–50 m đối chiếu ít nhất hai camera nếu thấy được và một cụm LiDAR riêng; ghi quyết định giữ/thêm/bỏ kèm ID. Mục tiêu đề xuất là **0 E5 được K1/K2 xác nhận còn sót**, nhưng chỉ số vòng 1 phải chốt sau khi Huyền/Hoà xác minh audit.
- Huyền/Hoà cần xác nhận các ca trong bảng và cung cấp căn cứ camera/3D cho những dòng đang ghi `cần xác minh`; Hân cập nhật số liệu báo cáo khi các quyết định đã được ghi nhận.

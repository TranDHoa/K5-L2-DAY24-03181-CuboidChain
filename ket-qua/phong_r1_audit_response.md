# Phong đối chiếu audit L3 vòng 1 · bản rà độc lập

**Cập nhật sau pull `4b96124` và tin nhắn Hân:** Hân đã loại 13 dòng K2 L3 trùng; `audit_log_r1.csv` hiện có 108 dòng khác nhau, L3 vẫn có 49 dòng. Hai bảng `id_maps/map_r1_L3_K1.csv` và `map_r1_L3_K2.csv` đã có; 59 hộp K1 dùng lại ID gốc T, còn #64802, #64832, #64854 và #64855 là ID mới không ánh xạ về T. Hân **chỉ xác nhận đã tổng hợp** 49 dòng; kết luận từng ca vẫn chờ Huyền và Hoà rà lại. Đối chiếu bên dưới ghi lại thời điểm trước pull để giữ dấu vết quyết định.

**Nguồn đối chiếu:** `snapshots/r1_L3_T.csv` (87 hộp), `r1_L3_K1.csv` (63 hộp), `r1_L3_K2.csv` (64 hộp), `audit_log_r1.csv`, ảnh camera và LiDAR local. Các số trùng lặp và ID mới ở phần dưới ghi lại trạng thái lúc commit `81e8bd8`; bản cập nhật phía trên nêu trạng thái sau pull của Hân. Đây là phản hồi của tác giả L3, **không thay kết luận từng ca của Huyền/Hoà hoặc quyết định Coach**.

## Kiểm toàn vẹn số liệu

- `audit_log_r1.csv` có 100 dòng dữ liệu nhưng chỉ **87 dòng khác nhau**: 13 dòng K2 L3 bị lặp nguyên văn một lần. L3 có 62 dòng vật lý, **49 dòng khác nhau** (36 K1, 13 K2). Cả 49 dòng L3 đều ghi `CẦN XÁC MINH` hoặc `cần xác nhận` trong ghi chú. Không dùng 62 hoặc 49 làm số lỗi cá nhân đã chốt.
- K1 khôi phục task nên dùng ID mới. Chênh lệch 87 → 63 hộp là chênh lệch ròng, **không đồng nghĩa 24 hộp T sai**. Có thể ghép 50 hộp theo cùng frame và tâm XYZ trùng đến 0,001 m; 9 hộp khác có tâm gần dưới 0,5 m với ứng viên T duy nhất rõ ràng. Các ca đổi lớp, xóa hoặc thêm phải dựa vào audit và ảnh, không ép ánh xạ theo khoảng cách.
- `script_eval_r1_v2.json` được tạo trước audit L3 mới: trường `audit_so_duoc=29` không đại diện cho toàn bộ 87 dòng audit khác nhau hiện tại.

## Các kết luận liên quan trực tiếp đến hộp tác giả

| Ca | Bằng chứng đối chiếu | Nhận định của Phong |
| --- | --- | --- |
| E8 K2 của 8 hộp gốc #5494, #5495, #5765, #5602, #5536, #5764, #5603, #5571 (ID task khôi phục lần lượt #64808, #64810, #64813, #64827, #64828, #64829, #64835, #64846) | T và K1 đều có `occluded=1`; K2 đổi thành 0. Cam09 cho thấy van #5765 bị xe phía trước che, bus #5602 bị xe trắng che và bus #5764 bị dải cây che. Cam07 cho thấy #5536 sau lan can; cam05 cho thấy Truck #5571 sau dải cây và thân cây. #5494/#5603 cũng có phần xe sau cây, nhưng mức che cần so lại từng góc. #5495 có người/vật sát bên, chưa đủ chắc để kết luận vật che. | Không thể tự động tính cả 8 dòng E8 là lỗi tác giả. Cần Hòa xác minh từng vật che theo `R-03181-01`; trước mắt giữ trạng thái tranh luận. |
| K1 E3 #5571 → #64846 Truck | T cao 2,700 m, chứa 1.582 điểm; đáy −1,305 m so nền ước lượng −1,319 m. K1 cao 3,178 m (+17,71%), chứa 1.784 điểm nhưng đáy −1,727 m so nền ước lượng −1,220 m. Trên cam05, hai hộp có đỉnh gần như nhau; K1 chủ yếu kéo đáy xuống dưới dải cây. | Chưa có bằng chứng hộp T sai kích thước. Cần Side view và nền thật tại xe trước khi chốt E3; nền tự động ở dải cây chỉ là tham khảo. |
| K1 E5 Car #64854, `s05f37` | Tâm cách LiDAR 36,75 m; 31 điểm trong hộp K1. Cam05/cam09 có hình xe trắng nhỏ sau dải cây; R0 từng có #5564 gần đây nhưng tác giả xóa vì hộp cũ chiếu lên cây. | Có khả năng là vật thật bị bỏ sót; cần xác nhận cụm 3D của xe tách khỏi tán cây và đánh giá hộp mới. Chưa chốt E5. |
| K2 E5 Cyclist #64856, `s03f10` | Tâm cách LiDAR 38,02 m; 25 điểm trong hộp K2. Cam03/cam07 có người và xe hai bánh ở vùng chiếu. Hộp K2 cũng ôm cột trắng và sát một người khác. | Ứng viên bỏ sót có cơ sở, nhưng lớp/ranh giới hộp và `occluded=0` cần kiểm lại. Chưa dùng làm số lỗi chính thức. |
| K1 xóa #5425 E6 | Cam07 qua frame liền kề cho thấy người ở cạnh hoặc trên xe hai bánh; 52 điểm trong hộp T, phần dưới bị cây che. | Không thể kết luận là hộp ma chỉ từ việc K1 đã xóa. Cần Huyền nêu vật thay thế hoặc căn cứ xóa. |
| Bus K1/K2 #64855, `s05f37` | Xe buýt thật trên cam03, nhưng tâm (4,249; −59,758) m, cách LiDAR **59,91 m**; T không gán xe ngoài 50 m. | Không tính là E5 của tác giả theo guideline v0. Người kiểm cần bỏ hộp hoặc có quyết định đổi phạm vi được duyệt. |

## Bước Phong có thể làm trước vòng 2

- Điểm cần rèn theo dữ liệu hiện có: quét vật nhỏ và xe sau dải cây ở khoảng 30–50 m. Có **2 ứng viên E5 tác giả** trong audit L3 (#64854 và #64856), trong đó #64856 có bằng chứng ảnh và 25 điểm nhưng hộp chưa sạch; số lỗi chính thức vẫn chưa xác định. Chưa đưa tỷ lệ lỗi cá nhân vào `member_report_v0.md` khi các dòng audit còn ghi cần xác minh.
- Hành động đo được cho L3 vòng 2: quét **6/6 frame** cả vùng không có pre-label; mỗi ứng viên 30–50 m đối chiếu ít nhất hai camera nếu thấy được và một cụm LiDAR riêng; ghi quyết định giữ/thêm/bỏ kèm ID. Mục tiêu đề xuất là **0 E5 được K1/K2 xác nhận còn sót**, nhưng chỉ số vòng 1 phải chốt sau khi Huyền/Hoà xác minh audit.
- Hân đã loại 13 dòng K2 L3 trùng và ánh xạ ID sau bản rà đầu. Huyền/Hoà cần xác nhận các ca trong bảng và cung cấp căn cứ camera/3D cho những dòng đang ghi `cần xác minh`.

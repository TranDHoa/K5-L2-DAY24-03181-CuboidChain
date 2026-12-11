# Rà sơ bộ trước lượt T vòng 2 · L3

Ngày 11/12/2026. Phạm vi: task CVAT 50/job 60 và sáu frame L3 trong `schedule_r2.csv`. Đây là bước kiểm tra đầu vào, **chưa phải snapshot T vòng 2 hoặc audit vòng 2**.

## Tình trạng dữ liệu

- Task CVAT hiện có 87 cuboid; các ID và trường xuất ra khớp `snapshots/r1_L3_T.csv`. Chưa sửa annotation trong bước này.
- Đã xem ảnh camera phía trước (cam09) có chiếu cuboid cho cả sáu frame: `s01f32`, `s02f28`, `s03f10`, `s03f57`, `s04f52`, `s05f37`. Đây là rà tổng quan 2D, chưa thay thế việc kiểm tất cả camera và LiDAR cho từng ca.
- `checks.py` trên snapshot T vòng 1 gắn 44 cờ: 34 E8, 7 E6, 3 E2. Cờ là ứng viên kiểm tra, không phải 44 lỗi đã xác nhận. Đối chiếu snapshot K1 cho thấy 20/34 hộp bị gắn E8 đã bị xóa, 14 hộp còn lại được giữ; kết quả K1 không tự xác lập đúng/sai của từng cờ.

## Cờ đã có quyết định trong bước rà sơ bộ

| Frame | ID | Cờ | Quyết định | Căn cứ |
| --- | --- | --- | --- | --- |
| `s01f32` | #5411 | E6 · `R_HEDGE` | Giữ Car | Hộp chiếu lên xe trắng sát bên trong cam05; 970 điểm LiDAR trong hộp hiện hành. Cờ hàng cây không phù hợp với vật thể quan sát được. |
| `s03f57` | #5505 | E6 · `R_HEDGE` | Giữ Car | Hộp chiếu lên xe trắng sát bên trong cam05; 1.275 điểm LiDAR trong hộp hiện hành. Cờ hàng cây không phù hợp với vật thể quan sát được. |

Hai quyết định này chỉ xử lý cờ E6 nêu trên, không khẳng định mọi thuộc tính hình học của hai hộp đều chính xác. Còn 42 cờ chưa có quyết định trong bước rà sơ bộ.

## Ca cần đối chiếu tiếp

| Frame | ID/vùng | Nhận định hiện có | Bước cần làm trước khi quyết định |
| --- | --- | --- | --- |
| `s01f32` | #5425 | Camera cho thấy người và xe hai bánh ở gần nhau; tư thế lái chưa rõ. | Kiểm camera độ phân giải gốc và cụm điểm 3D để phân biệt Cyclist/Pedestrian. |
| `s01f32` | Vùng xe xám xa sau bụi | Ảnh có dạng xe, nhưng điểm LiDAR có thể thuộc bụi cây. | Chỉ thêm hộp khi tách được cụm 3D riêng. |
| `s03f10` | #5765 | Van trắng là vật thật; mục đích chở người hay hàng chưa rõ. | Đối chiếu các camera và frame liền kề trước khi đổi Car/Truck. |
| `s03f57` | #5764 | Có xe buýt sau hàng cây; độ cao đáy hộp so với đường địa phương còn mơ hồ. | Xem LiDAR từ bên hông và ước lượng mặt đường, không dời hộp chỉ để hết cờ E2. |
| `s05f37` | Vùng xe trắng nhỏ sau hàng cây | Có hình giống xe nhỏ; chưa tách được instance 3D khỏi các xe đã gắn hộp. | Kiểm nhiều camera và LiDAR trước khi thêm E5. |

Các ca trên là ca đã được chuyển K1 vòng 1 trong `phong_pending_review.csv`; bước rà sơ bộ chưa đóng ca nào. Những hộp hiện ra trên hàng cây hoặc bị che trong ảnh cam09 cần được kiểm lại bằng nhiều hướng nhìn trước khi giữ, sửa hay xóa. Không suy ra E6/E8 chỉ từ phép chiếu một camera.

Ba hộp có cờ E2 cũng cần ưu tiên xem mặt đường và cụm điểm 3D: #5471 (`s02f28`, đáy cao hơn mặt đất ước lượng 1,06 m, 106 điểm trong hộp), #5527 (`s03f57`, cao hơn 0,74 m, 155 điểm) và #5557 (`s04f52`, thấp hơn 0,40 m, 27 điểm). Trên cam09, #5527 chiếu vào vùng cây bên trái; trên cam03, #5557 chiếu vào vùng đường/rào không thấy xe rõ. Ước lượng mặt đất và ảnh đơn lẻ chưa đủ để kết luận xóa hay dịch hộp. Cả ba giữ trạng thái chờ kiểm LiDAR chi tiết.

## Điều kiện để bàn giao T vòng 2

1. Kiểm từng cờ bằng camera và LiDAR; ghi quyết định cùng căn cứ, kể cả trường hợp giữ nguyên.
2. Quét vùng 30–50 m và vùng chưa có hộp trên đủ sáu frame để tìm E5.
3. Xuất `snapshots/r2_L3_T.csv` trực tiếp từ task sau khi hoàn tất rà; chạy `checks.py` trên bản xuất đó và ghi các cờ còn lại.
4. Nếu còn ca cần K1 phân xử, giữ chúng trong danh sách bàn giao; không giảm chỉ số cá nhân bằng cách bỏ qua ca chưa chắc.

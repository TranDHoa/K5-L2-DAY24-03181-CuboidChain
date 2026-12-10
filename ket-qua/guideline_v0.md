# Guideline v0 · Nhóm 03181 · Phong soạn

**Phạm vi:** 24 frame trong `schedule.csv`; chỉ 5 lớp Car, Truck, Bus, Pedestrian, Cyclist; tâm vật cách LiDAR ≤50 m. Mỗi vật một cuboid **Shape** theo frame. So Top, Side, Front với camera trước khi lưu. Bản này cần cả nhóm chốt trước lượt T; ca mơ hồ ghi chờ phân xử.

| Rule ID | Quy tắc thao tác và tiêu chí kiểm | Lỗi |
| --- | --- | --- |
| `R-03181-01` | **Che khuất:** bật `occluded=1` khi có vật khác che một phần nhận ra được của vật trên camera; nếu không thì 0. Nếu không xác định được vật che, ghi ca chờ phân xử. | E8 |
| `R-03181-02` | **Thưa điểm:** vẽ khi LiDAR cho thấy ≥20% thể tích dự kiến (chốt đầu trên của vùng 15–20% từ Day 13). Dưới ngưỡng chỉ giữ nếu camera rõ và suy luận được ba chiều. Dưới 5 điểm trong hộp là cờ soi lại, không phải lệnh xóa. | E5/E6 |
| `R-03181-03` | **Hướng:** xem camera để xác định đầu/đuôi; sau chỉnh, yaw lệch ≤30° so với hướng vật. Lệch >30° ghi E1 chính, >90° ghi E1 nặng. | E1 |
| `R-03181-04` | **Đáy:** đo `z_tâm − h/2` ở Side view so với mặt đường tại vật; chênh tuyệt đối ≤0,30 m. Chênh >0,30 m ghi E2; dời cả hộp để giữ chiều cao. | E2 |
| `R-03181-05` | **Car/Truck:** bán tải hoặc xe có thùng chở hàng tách khoang lái là Truck; van chở người và thân chở khách liền khoang là Car. Đối chiếu thêm chiều dài/rộng/cao với Bảng 4.3 Day 13; nếu ảnh và kích thước mâu thuẫn, ghi ca chờ phân xử, không đoán lớp. | E4 |
| `R-03181-06` | **Hình học:** căn sáu mặt sát điểm vật trên ba view. Mục tiêu kích thước ±5% cho Car/Truck/Bus, ±10% cho Pedestrian/Cyclist theo Day 13; khi audit Day 24, lệch >15% một chiều hoặc ngoài Bảng 4.3 là E3. Tâm lệch rõ >0,30 m so cụm điểm là dấu hiệu E7. | E3/E7 |
| `R-03181-07` | **Độ phủ:** quét cả vùng ≤50 m, kể cả nơi không có pre-label. Vật đủ điểm hoặc thấy rõ trên camera mà thiếu hộp là E5: ≤30 m mức nặng, >30–50 m mức chính. | E5 |

**Mã lỗi:** E1 hướng, E2 đáy, E3 kích thước, E4 lớp, E5 thiếu vật, E6 hộp ma, E7 lệch tâm, E8 che khuất. Mức chuẩn theo mục 8.1 của `docs/lab-day24.html`; E4 Pedestrian↔Cyclist là nặng, E8 là nhẹ. Chỉ thêm E9/E10 nếu nhóm định nghĩa rõ trước lượt T.

**Audit:** ghi frame, box ID nếu có, mã lỗi, mức `nang/chinh/nhe`, nguồn `T/K1/PL`, Rule ID và bằng chứng đo/quan sát trong `ghi_chu`. E5 chưa có hộp ở snapshot trước kiểm thì để trống `box_id` và mô tả vị trí. Không tự nhận đề xuất đổi quy tắc là đã duyệt.

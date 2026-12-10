# Guideline v1 · bản chuẩn bị của PHONG · chưa có hiệu lực

**Trạng thái:** Hân đồng ý trình Coach cả ĐX-01..03, ưu tiên ĐX-02; **chưa phải quyết định duyệt**. `cr_form.csv` vẫn ghi `cho_duyet`, ô người duyệt trống. Theo mục 8.4 của lab, nhóm tiếp tục áp dụng guideline v0 cho tới khi Coach duyệt và ghi rõ mã, nội dung. Bản này giúp nhóm rà nội dung và sẽ chỉ được đổi tên thành `guideline_v1.md` sau khi quyết định được ghi rõ.

**Phạm vi giữ nguyên từ v0:** 24 frame trong `schedule.csv`; 5 lớp Car, Truck, Bus, Pedestrian, Cyclist; tâm vật cách LiDAR ≤50 m; mỗi vật một cuboid Shape theo frame. So Top, Side, Front và camera trước khi lưu; ca mơ hồ ghi chờ phân xử.

| Rule ID | Quy tắc đang có hiệu lực, giữ nguyên văn từ v0 | Lỗi |
| --- | --- | --- |
| `R-03181-01` | **Che khuất:** bật `occluded=1` khi có vật khác che một phần nhận ra được của vật trên camera; nếu không thì 0. Nếu không xác định được vật che, ghi ca chờ phân xử. | E8 |
| `R-03181-02` | **Thưa điểm:** vẽ khi LiDAR cho thấy ≥20% thể tích dự kiến (chốt đầu trên của vùng 15–20% từ Day 13). Dưới ngưỡng chỉ giữ nếu camera rõ và suy luận được ba chiều. Dưới 5 điểm trong hộp là cờ soi lại, không phải lệnh xóa. | E5/E6 |
| `R-03181-03` | **Hướng:** xem camera để xác định đầu/đuôi; sau chỉnh, yaw lệch ≤30° so với hướng vật. Lệch >30° ghi E1 chính, >90° ghi E1 nặng. | E1 |
| `R-03181-04` | **Đáy:** đo `z_tâm − h/2` ở Side view so với mặt đường tại vật; chênh tuyệt đối ≤0,30 m. Chênh >0,30 m ghi E2; dời cả hộp để giữ chiều cao. | E2 |
| `R-03181-05` | **Car/Truck:** bán tải hoặc xe có thùng chở hàng tách khoang lái là Truck; van chở người và thân chở khách liền khoang là Car. Đối chiếu thêm chiều dài/rộng/cao với Bảng 4.3 Day 13; nếu ảnh và kích thước mâu thuẫn, ghi ca chờ phân xử, không đoán lớp. | E4 |
| `R-03181-06` | **Hình học:** căn sáu mặt sát điểm vật trên ba view. Mục tiêu kích thước ±5% cho Car/Truck/Bus, ±10% cho Pedestrian/Cyclist theo Day 13; khi audit Day 24, lệch >15% một chiều hoặc ngoài Bảng 4.3 là E3. Tâm lệch rõ >0,30 m so cụm điểm là dấu hiệu E7. | E3/E7 |
| `R-03181-07` | **Độ phủ:** quét cả vùng ≤50 m, kể cả nơi không có pre-label. Vật đủ điểm hoặc thấy rõ trên camera mà thiếu hộp là E5: ≤30 m mức nặng, >30–50 m mức chính. | E5 |

**Mã lỗi giữ nguyên:** E1 hướng, E2 đáy, E3 kích thước, E4 lớp, E5 thiếu vật, E6 hộp ma, E7 lệch tâm, E8 che khuất. Audit ghi frame, ID, mã lỗi, mức, nguồn T/K1/PL, Rule ID và bằng chứng; E5 chưa có hộp ở snapshot trước kiểm để trống `box_id` và mô tả vị trí.

## Changelog chờ quyết định

| Đề xuất | Rule ID | Trạng thái hiện tại | Nếu được duyệt |
| --- | --- | --- | --- |
| ĐX-01 | `R-03181-02` | `cho_duyet` | Bổ sung điều kiện xác nhận người đang lái/ngồi trên xe hai bánh trước khi giữ Cyclist pre-label. |
| ĐX-02 | `R-03181-06` | `cho_duyet` | Bổ sung đối chiếu thân xe và cụm điểm ở ít nhất hai view trước khi giữ Car pre-label ở vùng cây/xe ego. |
| ĐX-03 | `R-03181-05` | `cho_duyet` | Bổ sung bước quét Bus thiếu hộp, chỉ trong phạm vi 50 m. |

Chưa có Rule ID nào được đổi nội dung trong bản có hiệu lực. Khi có quyết định, ghi mã đề xuất, người duyệt, ngày và câu chữ được duyệt vào changelog; chỉ sau đó cập nhật quy tắc và script liên quan. Bus #64855 ở L3 K1/K2 có tâm 59,91 m nên không dùng để mở rộng phạm vi khi chưa có quyết định.

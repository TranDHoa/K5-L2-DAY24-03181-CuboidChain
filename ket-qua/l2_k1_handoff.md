# Bàn giao L2 sau K1 vòng 1

- Nguồn: backup CVAT của Hân từ task 37, job 56. ZIP gốc SHA-256 `ad58c320c465924e66266689f1665c9fbca8cc810400848015a5f17f6a39840c`. File `r1_L2_T.csv` Hân gửi riêng trùng byte với `snapshots/r1_L2_T.csv` trong repo; 61/61 cuboid khớp nhãn trong backup về frame, lớp, hình học và `occluded`.
- Cách kiểm thực tế: khôi phục backup thành task 51, job 61 trên CVAT local của Phong; đối chiếu ảnh camera và điểm LiDAR từ sáu frame. Đây là bản sao của task tác giả, **không phải thao tác trực tiếp trên máy Hân**.
- CVAT đổi toàn bộ ID khi khôi phục. Bảng ánh xạ 61 ID gốc ↔ ID trên bản sao nằm trong `local/phong/l2_task51_id_map.csv` và không lên Git. Snapshot K1 giữ ID gốc cho 49 hộp còn lại; hộp thêm mới mang ID 5666 trên task 51. Khi Huyền khôi phục backup K1, cần đối chiếu lại hình học để ánh xạ ID mới trước khi ghi audit K2.
- Kết quả K1: từ 61 hộp T, xóa 12 E6, thêm 1 E5, sửa `occluded` của 2 hộp E8; còn 50 cuboid trong `snapshots/r1_L2_K1.csv`. Nhật ký 15 dòng tương ứng ở `audit_log_r1.csv`. Snapshot K1 SHA-256 `6ead743e145d565f64621b9fc452bd6cab44855bf30a3f99e522e588bf07fb55` (CSV chuẩn hóa xuống dòng LF, không đổi dữ liệu).
- Backup để Huyền kiểm K2: `local/phong/DAY24-03181-L2-K1-task51-backup.zip`, SHA-256 `69dcb5a3cce79348b5226a273a4565f582225382d3459530502bd58e9924f2c`. Đã kiểm ZIP: 6 PCD, 42 JPG, 50 cuboid, CRC hợp lệ; khớp 50/50 với snapshot K1. Chuyển ZIP qua kênh riêng, không đưa lên fork Public.

## Ca chuyển K2 xem thêm

Các mục dưới đây là **nghi vấn**, chưa ghi thành lỗi đã xác nhận hoặc tự sửa:

| Frame | ID gốc / ứng viên | Việc cần xác minh |
| --- | --- | --- |
| `s01f09` | 15892 | Hộp Car dài 3.17 m chiếu vào hàng cây; có thể có xe bị che. Kiểm 3D và camera trước khi quyết định E3/E6. |
| `s01f09` | 15904 | Đáy cao hơn ước lượng mặt đường khoảng 0.84 m; camera cho thấy cây và một van phía sau. Xác minh hộp thuộc xe hay cây. |
| `s02f45` | 15968 | Car bị lan can che trên camera; mô hình ảnh không hỗ trợ nhưng có 227 điểm LiDAR. Xem `occluded` và hình học, không xóa chỉ theo mô hình. |
| `s03f44` | 16002, 16003 | Xe xa có 24 và 13 điểm trong hộp; ảnh bị xe gần che một phần. Kiểm có vật độc lập hay không. |
| `s05f46` | ứng viên r0 16054 | Xe công trình màu xanh có thể nằm trong 50 m, có 111 điểm trong hộp pre-label nhưng lớp/kích thước chưa xác định chắc. Kiểm E5 và Car/Truck. |

Mô hình YOLO trên camera chỉ dùng để gợi ý vùng cần kiểm. Nó không quyết định nhãn 3D; nhiều gợi ý thực tế trùng xe đã có ID khác hoặc là xe ngoài phạm vi 50 m.

Snapshot K2 L2 của Huyền và bảng ánh xạ ID đã có trên Git. Đối chiếu K1 → K2 theo từng hộp, các ID chưa ghép và giới hạn khi diễn giải nằm trong `phong_l2_k2_snapshot_review.md`; audit lượt K2 L2 vẫn chưa có.

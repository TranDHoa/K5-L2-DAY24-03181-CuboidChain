# Chỉ số cá nhân PHONG trước vòng 2

**Phạm vi:** vai tác giả L3 ở vòng 1, 6 frame; snapshot `snapshots/r1_L3_T.csv` có 87 cuboid. Người dùng cho biết Hân, với vai trò trưởng nhóm, đã xác nhận kết quả audit sau pull. File `audit_log_r1.csv` hiện có 108 dòng không trùng, trong đó 49 dòng L3; ghi chú L3 vẫn chứa cụm “cần xác minh/xác nhận”, nên cần đồng bộ lại câu chữ trong nhật ký nếu xác nhận này áp dụng cho từng ca.

| Chỉ số chọn | Vòng 1 | Mục tiêu vòng 2 | Cách đo |
| --- | ---: | ---: | --- |
| E5 do Phong làm tác giả, trên 10 hộp L3 T | **0,23** = 2 / 87 × 10 | **0** | Đếm dòng E5 `nguon_loi=T` do K1/K2 xác nhận ở L3, chia cho số hộp `r2_L3_T.csv`, nhân 10. Không tính vật ngoài bán kính 50 m. |

Hai ứng viên E5 trong nhật ký là Car #64854 ở `s05f37` (K1, 36,75 m) và Cyclist #64856 ở `s03f10` (K2, 38,02 m). Ảnh có dấu hiệu vật thật ở cả hai vị trí; #64856 có 25 điểm LiDAR trong hộp K2 nhưng hộp còn ôm cột và sát người khác. Chỉ số trên là **số theo nhật ký được người dùng báo đã xác nhận**, không khẳng định hình học các hộp K1/K2 đã đúng. Đối chiếu chi tiết ở `phong_r1_audit_response.md`.

**Hành động của Phong ở vòng 2:** quét đủ **6/6 frame L3**, gồm vùng 30–50 m sau dải cây và nơi không có pre-label; với mỗi ứng viên nhỏ, đối chiếu camera khả dụng và cụm LiDAR riêng trước khi giữ/thêm/xóa hộp. Ghi số frame đã quét và quyết định từng ứng viên. Mục tiêu 0 E5 được K1/K2 xác nhận còn sót trên snapshot T vòng 2.

Audit L3 cũng quy 1 E3 và 8 E8 cho tác giả, tổng **11 dòng T / 87 hộp = 1,26 lỗi trên 10 hộp** theo nhật ký. Tám E8 là các hộp T/K1 bật `occluded=1` nhưng K2 đổi thành 0; ảnh camera ở nhiều ca vẫn thấy vật che. Chưa dùng E8 làm điểm yếu cá nhân đã được Phong đồng thuận về bằng chứng. Chỉ số E5 được chọn vì liên quan trực tiếp đến quét vật bỏ sót và có hành động cải thiện đo được.

Vòng 2 chưa có snapshot hoặc audit có dữ liệu, nên chưa ghi kết quả trước/sau. Vai K1 L2 của Phong chưa có snapshot K2 L2 để đo lỗi bỏ lọt vòng 1.

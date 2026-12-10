# Chỉ số cá nhân PHONG trước vòng 2 · bản chờ xác minh

**Phạm vi:** vai tác giả L3 ở vòng 1, 6 frame; snapshot `snapshots/r1_L3_T.csv` có 87 cuboid. Hân xác nhận đã **tổng hợp** 49 dòng audit L3 (36 K1, 13 K2) sau khử trùng và ánh xạ ID; **kết luận từng ca vẫn chờ Huyền và Hoà rà lại**. Vì vậy chưa có tỷ lệ lỗi cá nhân chính thức.

| Chỉ số dự kiến chọn | Ứng viên vòng 1, chưa chốt | Mục tiêu đề xuất vòng 2 | Cách đo khi audit đã xác minh |
| --- | ---: | ---: | --- |
| E5 do Phong làm tác giả, trên 10 hộp L3 T | **2 ứng viên / 87 hộp = 0,23**, chưa phải lỗi đã xác nhận | **0**, sau khi chốt chỉ số vòng 1 | Đếm dòng E5 `nguon_loi=T` do K1/K2 xác nhận ở L3, chia cho số hộp snapshot T cùng vòng, nhân 10. Không tính vật ngoài bán kính 50 m. |

Hai ứng viên E5 trong nhật ký là Car #64854 ở `s05f37` (K1, 36,75 m) và Cyclist #64856 ở `s03f10` (K2, 38,02 m). Ảnh có dấu hiệu vật thật ở cả hai vị trí; #64856 có 25 điểm LiDAR trong hộp K2 nhưng hộp còn ôm cột và sát người khác. **Không chuyển 2 ứng viên thành 2 lỗi chính thức** cho đến khi Huyền/Hoà xác nhận từng ca. Đối chiếu chi tiết ở `phong_r1_audit_response.md`.

**Hành động chuẩn bị cho vòng 2:** quét đủ **6/6 frame L3**, gồm vùng 30–50 m sau dải cây và nơi không có pre-label; với mỗi ứng viên nhỏ, đối chiếu camera khả dụng và cụm LiDAR riêng trước khi giữ/thêm/xóa hộp. Ghi số frame đã quét và quyết định từng ứng viên. Chỉ chốt mục tiêu 0 E5 khi chỉ số vòng 1 được xác minh theo cùng cách đo.

Audit L3 còn **ứng viên** 1 E3 và 8 E8 nguồn T, tổng cộng 11 dòng T / 87 hộp = 1,26 **dòng audit đề xuất** trên 10 hộp, không phải tỷ lệ lỗi đã chốt. Tám E8 là các hộp T/K1 bật `occluded=1` nhưng K2 đổi thành 0; ảnh camera ở nhiều ca vẫn thấy vật che. Chưa dùng E8 làm điểm yếu cá nhân đã được Phong đồng thuận về bằng chứng. Chỉ số E5 được chọn để chuẩn bị hành động vì liên quan trực tiếp đến quét vật bỏ sót.

Vòng 2 chưa có snapshot hoặc audit có dữ liệu, nên chưa ghi kết quả trước/sau. Vai K1 L2 của Phong đã có snapshot K2 L2 và bảng ánh xạ ID; đối chiếu sơ bộ nằm trong `phong_l2_k2_snapshot_review.md`. Chưa có audit lượt K2 L2 hoặc quyết định từng ca để đo lỗi bỏ lọt vòng 1.

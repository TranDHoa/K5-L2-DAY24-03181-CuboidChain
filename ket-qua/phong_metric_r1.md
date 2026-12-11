# Chỉ số cá nhân PHONG trước vòng 2

**Phạm vi:** vai tác giả L3 ở vòng 1, 6 frame; snapshot `snapshots/r1_L3_T.csv` có 87 cuboid. Nhóm đã rút 49 dòng L3 từng ở bản audit sơ bộ; `audit_log_r1.csv` hiện có 37 dòng và **không có dòng L3**. Không có audit L3 hiện hành để xác lập tỷ lệ lỗi cá nhân; vắng dòng audit không đồng nghĩa không có lỗi.

## Chỉ số quá trình Phong chọn

Điểm cần cải thiện là số ca tác giả vẫn phải chuyển K1 phân xử khi bàn giao. `phong_pending_review.csv` có **5 ca trên 87 hộp T**, tương đương **0,57 ca/10 hộp** (giá trị chưa làm tròn: 50/87). Hai ca chưa có box ID vẫn được tính vì tác giả đã ghi vùng nghi thiếu vật. Mục tiêu vòng 2 là **≤0,25 ca/10 hộp** trên cùng sáu frame L3, đo tại thời điểm Phong bàn giao snapshot `r2_L3_T.csv` cho K1.

Vòng 2 dùng cùng định nghĩa: đếm các dòng trong danh sách ca tác giả chuyển K1 vì nhãn hoặc quyết định giữ/thêm/xóa còn cần phân xử; chia cho số hộp `r2_L3_T.csv` rồi nhân 10. Mọi ca đã đóng phải có quyết định và căn cứ camera/LiDAR trong nhật ký rà, không được giảm tử số bằng cách bỏ qua vùng mơ hồ. Hân làm K1 có thể kiểm lại các quyết định này. Đây là **chỉ số chất lượng bàn giao**, không phải tỷ lệ lỗi cuboid hay bằng chứng nhãn đã tốt hơn. Chỉ dùng để tính điểm cải thiện nếu nhóm và Coach chấp nhận cùng định nghĩa đo cho hai vòng.

## Ứng viên chỉ số lỗi nhãn chưa dùng

| Chỉ số dự kiến chọn | Số gốc vòng 1 | Mục tiêu vòng 2 | Cách đo khi có audit đã xác minh |
| --- | ---: | ---: | --- |
| E5 do Phong làm tác giả, trên 10 hộp L3 T | **Chưa xác lập** | Đề xuất **0** nếu số gốc được xác nhận lớn hơn 0 | Đếm E5 `nguon_loi=T` do K1/K2 xác nhận ở L3, chia cho số hộp snapshot T cùng vòng, nhân 10. Không tính vật ngoài bán kính 50 m. |

Đối chiếu snapshot gợi ra hai vị trí có thể bị bỏ sót: Car #64854 ở `s05f37` (K1, 36,75 m) và Cyclist #64856 ở `s03f10` (K2, 38,02 m). Ảnh có dấu hiệu vật thật ở cả hai vị trí; hộp #64856 có 25 điểm LiDAR nhưng còn ôm cột và sát người khác. Hai vị trí này **không có dòng trong audit hiện hành**. Tỷ số 2/87 từng tính từ bản sơ bộ không dùng làm số gốc hoặc điểm cải thiện. Đối chiếu chi tiết ở `phong_r1_audit_response.md`.

**Hành động chuẩn bị cho vòng 2:** quét đủ **6/6 frame L3**, gồm vùng 30–50 m sau dải cây và nơi không có pre-label; với mỗi ứng viên nhỏ, đối chiếu camera khả dụng và cụm LiDAR riêng trước khi giữ/thêm/xóa hộp. Ghi số frame đã quét và quyết định từng ứng viên. Chỉ chốt mục tiêu 0 E5 khi số gốc được xác minh và lớn hơn 0; nếu số gốc bằng 0, cần chọn chỉ số và mục tiêu khác để có phép so sánh hợp lệ.

Snapshot T/K1/K2 vẫn cho thấy các thay đổi kích thước và `occluded` cần đối chiếu. Chúng không được đưa vào tử số E3/E8 của Phong khi chưa có quyết định kiểm được ghi trong audit. Chỉ số E5 được giữ như phương án chuẩn bị vì liên quan trực tiếp đến quét vật bỏ sót.

Vòng 2 chưa có snapshot hoặc audit có dữ liệu, nên chưa ghi kết quả trước/sau. Vai K1 L2 của Phong đã có snapshot K2 L2 và bảng ánh xạ ID; đối chiếu sơ bộ nằm trong `phong_l2_k2_snapshot_review.md`. Chưa có audit lượt K2 L2 hoặc quyết định từng ca để đo lỗi bỏ lọt vòng 1.

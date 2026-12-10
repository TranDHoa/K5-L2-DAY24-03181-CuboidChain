# Đối chiếu snapshot L2 sau K2 vòng 1 · PHONG

**Nguồn:** `snapshots/r1_L2_K1.csv` (50 hộp), `snapshots/r1_L2_K2.csv` (49 hộp) và `id_maps/map_r1_L2_K2.csv` (49 dòng). Bảng ID do Hân cung cấp ghép 44 hộp K2 với ID K1; snapshot K2 đã thay ID của các hộp ghép bằng ID K1. Năm hộp K2 chưa ghép giữ ID của task khôi phục. Đối chiếu dưới đây dựa trên CSV; chưa có nhật ký K2 L2 (`luot=3`) hoặc bằng chứng camera/3D của quyết định K2.

## Kết quả đối chiếu

- 44 cặp được ánh xạ: 41 cặp trùng toàn bộ trường trong snapshot; 3 cặp thay đổi tâm và yaw, giữ nguyên lớp, kích thước và `occluded`. Các thay đổi là `15884 → 64857` tại `s01f09` (tâm lệch 0,052 m, yaw lệch khoảng 178°), `15890 → 64863` tại `s01f09` (0,054 m, khoảng 177°) và `16002 → 64885` tại `s03f44` (0,068 m, khoảng 171°). Yaw gần 180° có thể mô tả cùng hướng trục hộp; vẫn cần xem ảnh/3D để đánh giá chỉnh sửa.
- Sáu ID K1 không nằm trong 44 cặp ghép; năm ID K2 chưa có ID K1. Chênh lệch ròng **50 → 49 hộp** không tương đương một lỗi K1, vì các hộp chưa ghép có thể là vật được sửa hoặc thay ID.
- Cả 49 tâm hộp K2 nằm trong bán kính 50 m tính từ gốc LiDAR theo tọa độ CSV.

| ID K1 chưa ghép | Frame, lớp K1 | ID K2 chưa ghép gần nhất trong cùng frame | Khoảng cách hai tâm |
| --- | --- | --- | ---: |
| `15892` | `s01f09`, Car | `64859` Truck | 2,28 m |
| `15904` | `s01f09`, Car | `64908` Car | 11,16 m |
| `15968` | `s02f45`, Car | Không có hộp K2 chưa ghép cùng frame | — |
| `15995` | `s03f44`, Car | `64891` Car | 17,02 m |
| `16003` | `s03f44`, Car | `64891` Car | 1,43 m |
| `5666` | `s05f46`, Car do K1 thêm | `64905` Car | 1,14 m |

ID K2 `64907` (Car, `s01f09`) cũng chưa ghép; tâm cách K1 `15892` 4,80 m. Bảng chỉ dùng khoảng cách tâm để chỉ vị trí cần xem lại; không xác nhận hai hộp là cùng vật. Đặc biệt, `16003`/`64891` và `5666`/`64905` ở gần nhau nhưng không thể tự gộp thành cặp nếu chưa kiểm hình học và vật trên camera. Các ca `15892`, `15904`, `15968`, `16003` và `5666` đã được nêu hoặc liên quan đến nghi vấn trong bàn giao K1.

## Cần ghi nhận từ lượt K2

Huyền cần cung cấp nhật ký `luot=3` cho L2, nêu ID gốc K1 hoặc cặp ID khi sửa/thay hộp, mã lỗi, nguồn lỗi, quyết định và căn cứ camera/3D. Hân có thể cập nhật bảng ánh xạ sau khi đối chiếu các hộp chưa ghép. Trước khi có các quyết định đó, **không coi sáu ID không còn trong ánh xạ là sáu lỗi K1**, cũng không tính năm ID K2 mới là năm E5.

# Báo cáo phần việc HUYEN · Nhóm 03181

Ngày dữ liệu: 10/12/2026

## 1. Phạm vi và nguyên tắc ghi nhận

Báo cáo này tổng hợp phần HUYEN đã làm và các kết quả vòng 2 do HAN thực hiện thay. Kết quả của HAN được dùng làm bằng chứng nhóm và phải ghi đúng người thực hiện; không quy các lượt đó thành sản phẩm cá nhân của HUYEN.

Nguồn chính: `TEAM.md`, `schedule.csv`, `schedule_r2.csv`, `session.md`, `audit_log_r1.csv`, `audit_log_r2.csv`, các snapshot và các bảng `qc_*_HAN.csv`.

## 2. Phần HUYEN đã thực hiện

### 2.1. Tác giả L4 vòng 1

- Phân công: HUYEN là tác giả L4 trên 6 frame.
- Snapshot có: `r0_L4.csv`, `r1_L4_T.csv`.
- Snapshot kiểm chéo L4 vòng 1 cũng có: `r1_L4_K1.csv`, `r1_L4_K2.csv`.
- Audit vòng 1 ghi 6 lỗi E5 của tác giả HUYEN ở các frame `s03f18`, `s04f04`, `s04f47`; HOA phát hiện và bổ sung hộp ở lượt K1.
- `audit_report_r1.json` tổng hợp 6 lỗi E5 của tác giả HUYEN.

Kết luận: **đã có bằng chứng hoàn thành phần tác giả L4 vòng 1**.

### 2.2. Snapshot L3 K1 và L2 K2 vòng 1

- Có `r1_L3_K1.csv` và map ID tương ứng.
- Có `r1_L2_K2.csv` và `map_r1_L2_K2.csv`.

Kết luận: **đã có bằng chứng xuất snapshot**, nhưng audit hiện hành chưa đủ để chốt toàn bộ quyết định từng ca. Không dùng riêng snapshot để tính lỗi cá nhân.

## 3. Kết quả vòng 2 do HAN làm thay

### 3.1. L2 vòng 2

`session.md` ghi HAN làm thay T, K1 và K2. Có các snapshot:

- `r2_L2_T.csv`: 49 hộp.
- `r2_L2_K1.csv`: 50 hộp.
- `r2_L2_K2.csv`: 51 hộp.

`qc_L2_R2_HAN.csv` ghi 7 ca:

- 3 ca giữ tạm chờ Coach phân xử: `s02f13/16759`, `s03f44/16772`, `s03f44/16773`.
- 1 hộp E6 được giữ vì có nhầm: `s05f46/16785`.
- 1 hộp E6 giữ và bật `occluded`: `s01f09/16743`.
- Thêm Truck tại `s05f46/16787`.
- Đổi Cyclist thành Pedestrian tại `s02f13/16758`.

Audit vòng 2 có 11 dòng L2: 8 dòng lượt 2 và 3 dòng lượt 3. Đây là kết quả nhóm do HAN thực hiện thay, không phải kết quả cá nhân HUYEN.

### 3.2. L4 vòng 2

`session.md` ghi HAN làm thay cả T, K1 và K2. Có các snapshot:

- `r2_L4_T.csv`: 77 hộp.
- `r2_L4_K1.csv`: 78 hộp.
- `r2_L4_K2.csv`: 78 hộp.

#### Lượt T do HAN làm thay

`qc_L4_R2_T_HAN.csv` ghi:

- 7 hộp bật `occluded`.
- 6 hộp loại ngoài phạm vi 50 m.
- 4 ca giữ tạm chờ kiểm: `64643`, `64667`, `64669`, `64753`.
- 1 ca E5 chờ K1 kiểm tại `s03f18`, ứng viên hộp `r0 64657`.
- Các ca giữ hộp gồm `64648`, `64715`, `64752`.

#### Lượt K1 do HAN làm thay

`qc_L4_R2_K1_HAN.csv` ghi:

- 5 ca bật `occluded` hoặc thêm hộp.
- 2 ca giữ tạm chờ K2: `64643`, `64667`, `64669` thuộc nhóm cần kiểm tiếp.
- Thêm Car tại `s03f18`, hộp CVAT `16866`.
- Loại 6 hộp ngoài phạm vi 50 m ở lượt T.

#### Lượt K2 do HAN làm thay

`qc_L4_R2_K2_HAN.csv` ghi:

- Giữ `occluded=0` cho `64643` và `64648`.
- Đảo hướng hộp `64648` / CVAT `16815` bằng 180°.
- Giữ tạm các cờ E7 `64667`, `64669`.
- Giữ `64715` và `64752`.
- Thu chiều rộng hộp `64753` từ 2,39 m xuống 2,10 m; chiều cao 2,58 m vẫn chưa xác minh đầy đủ.
- Giữ hộp Car bổ sung `64657` / CVAT `16866`.

Kết luận: đây là **bằng chứng kết quả nhóm do HAN làm thay**, chưa phải kiểm độc lập của HUYEN.

## 4. Các phần chưa có kết quả của HUYEN

- L2 K1 vòng 2: HAN làm thay.
- L3 K2 vòng 2: chưa có snapshot hoặc audit.
- L4 T vòng 2: HAN làm thay.
- QC5 toàn nhóm: đã có mẫu **60 cuboid** từ bộ K2 vòng 2 (L2 30, L4 30) trong `qc5.csv` và nhật ký **24 frame** trong `qc5-frames.csv`; tất cả 60 dòng đang ở trạng thái `ambiguous_pending=1` vì chưa có xác nhận camera/Side/Top/Front, và L1/L3 vòng 2 còn thiếu nên mẫu chưa phủ hết bốn phần việc.
- Chỉ số cải thiện cá nhân HUYEN: chưa đo vì không có lượt vòng 2 độc lập của HUYEN.

## 5. Các mục cần HUYEN kiểm lại trên camera/LiDAR

Các mục dưới đây có thể ảnh hưởng quyết định QC5. Hãy mở đúng frame và kiểm lần lượt camera + LiDAR. Không cần kiểm lại các hộp chỉ có quyết định rõ, trừ khi muốn xác nhận ngẫu nhiên.

### Ưu tiên 1 — ca đang chờ phân xử ở L2

| Frame / hộp | Nội dung cần kiểm | Câu hỏi cần trả lời |
|---|---|---|
| `s02f13` / `16759` | E8, 31 điểm, bị sedan phía trước che | Có phải một vật riêng không? Hộp có bám đúng vật không? Có bật `occluded` không? |
| `s03f44` / `16772` | E8, 25 điểm, xe/gương che; có xe buýt ở frame liền kề | Có một xe riêng không, hay chỉ là vật trùng/che? Hướng và kích thước có xác định được không? |
| `s03f44` / `16773` | E8, 11 điểm, dải cao 0,002 m, chưa ghép được ID | Có vật thật riêng không? Có đủ bằng chứng để giữ hộp không? |

### Ưu tiên 2 — các ca L4 còn bất định

| Frame / hộp gốc | CVAT vòng 2 | Nội dung cần kiểm |
|---|---:|---|
| `s03f18` / `64643` | `16812` | Người đi bộ có bị xe đạp che đáng kể không? Quyết định `occluded=0` hay `1`? |
| `s04f04` / `64667` | `16831` | E7 có thực sự là lệch tâm hay chỉ do điểm LiDAR dồn về phía đuôi? |
| `s04f04` / `64669` | `16833` | Điểm dồn về mặt trước có làm hộp lệch tâm không? Có cần dời hộp không? |
| `s05f17` / `64753` | `16864` | Có đủ camera/LiDAR để chốt chiều cao 2,58 m và kích thước sau khi thu rộng còn 2,10 m không? |
| `s03f18` / E5 ứng viên `r0 64657` | `16866` | Có phải một Car riêng sau van bạc không? Có đủ điểm để giữ hộp và kích thước ước lượng không? |

### Ưu tiên 3 — xác nhận thêm nếu có thời gian

| Frame / hộp | Nội dung cần kiểm |
|---|---|
| `s05f17` / `64715` | Cây ở mép phía sau có che đáng kể thân/bánh SUV không? |
| `s05f17` / `64752` | Hộp có đúng Truck riêng không; hàng cây chỉ che một phần hay che đến mức cần xử lý lại? |
| `s01f09` / `16743` | Mui xe trắng sau hàng cây có đủ để giữ Car và bật `occluded` không? |
| `s05f46` / `16787` | Truck thêm mới có đúng lớp, đáy và kích thước 4,48 × 2,06 × 3,03 m không? |
| `s02f13` / `16758` | Đối tượng là Pedestrian hay Cyclist; có đúng là người dắt xe không? |
| `s02f13` / `16788` | Cyclist thêm mới có phải người khác với người dắt xe không? |

## 6. Cách ghi kết quả kiểm lại

Với mỗi ca, ghi một dòng theo mẫu:

```text
frame | box_id | quyết định | class | occluded | giữ/sửa/xóa/thêm | bằng chứng camera | bằng chứng LiDAR | người xác nhận
```

Các quyết định khuyến nghị:

- `giữ`: vật riêng, hình học đủ tin cậy.
- `sửa`: vật đúng nhưng cần sửa class, yaw, tâm hoặc kích thước.
- `xóa`: hộp ma, vật trùng hoặc không có vật thật.
- `chờ Coach`: chưa đủ camera/LiDAR để kết luận.

## 7. Kết luận báo cáo

HUYEN đã hoàn thành chắc chắn phần tác giả L4 vòng 1 và đã tạo một số snapshot kiểm vòng 1. Các kết quả vòng 2 L2/L4 được đưa vào báo cáo nhóm theo đúng người thực hiện là HAN. Do L3 vòng 2 còn thiếu và QC5 chưa có mẫu/frame sweep, trạng thái nghiệm thu hiện tại là **HOLD**, chưa đủ cơ sở để Release.

## 8. Bằng chứng LiDAR đã đo cho các ca cần rà

Các backup vòng 1 mới thêm cho phép đo định lượng số điểm trong hộp và ước lượng mặt đường cục bộ. Kết quả lưu ở `local/huyen_lidar_evidence.md` và `local/huyen_lidar_evidence.json` (file nội bộ, không nộp lên fork).

Tóm tắt số đo:

| Phần | Frame | ID | Điểm trong hộp | Đáy hộp | Median vành đai 4–10 m |
|---|---|---:|---:|---:|---:|
| L3 | s01f32 | 5425 | 52 | -1,158 | -0,686 |
| L3 | s02f28 | 5471 | 106 | -0,721 | -0,525 |
| L3 | s03f10 | 5765 | 287 | -1,570 | -0,444 |
| L3 | s03f57 | 5527 | 155 | -0,994 | -0,905 |
| L3 | s03f57 | 5764 | 456 | -1,550 | 0,157 |
| L3 | s04f52 | 5557 | 27 | -2,424 | -1,432 |
| L2 | s01f09 | 15892 | 234 | -1,455 | -0,905 |
| L2 | s01f09 | 15904 | 71 | -1,330 | -0,975 |
| L2 | s02f45 | 15968 | 227 | -2,329 | -0,884 |
| L2 | s03f44 | 15995 | 82 | -1,261 | -0,565 |
| L2 | s03f44 | 16003 | 13 | -1,851 | -1,205 |
| L2 | s05f46 | 5666 | 2708 | -1,750 | -0,822 |

Ý nghĩa:

- `s03f44/16003` chỉ có 13 điểm: điểm yếu, cần camera để xác nhận có vật thật.
- `s05f46/5666` có 2708 điểm: mạnh, nhưng vẫn cần xác minh quan hệ với hộp K2 `64905`.
- `s02f28/5471` và `s03f57/5527` lệch đáy so với median nhỏ, chưa đủ căn cứ kết luận lỗi E2.
- Các median ở vùng nhiều vật (`5764`, `15968`) không đại diện cho mặt đường, nên không tự dời hộp.

Các số đo này là phép sàng lọc, **không thay thế kiểm camera/Top/Side/Front** và chưa được ghi thành dòng audit.

# Quyết định QC5 · Nhóm 03181

## Trạng thái: HOLD — có mẫu đủ hạn ngạch, nhưng còn ca chờ xác nhận

**Mẫu đã đủ hạn ngạch:** `qc5.csv` có **60 cuboid** lấy từ bộ K2 vòng 2, trong bán kính 50 m, phân tầng theo lớp và khoảng cách (L2 = 30, L4 = 30). **Frame sweep:** `qc5-frames.csv` có đủ 24 frame theo `schedule.csv`. **Nhưng** toàn bộ 60 mẫu đang ở trạng thái `ambiguous_pending=1`: mới có số đo LiDAR và snapshot, chưa có xác nhận camera/Top/Side/Front cho từng cuboid, và phần L1/L3 vòng 2 còn thiếu hoàn toàn.

Vì vậy quyết định là **HOLD**, không phải Release và không phải Rework.

## Căn cứ

1. Thiếu toàn bộ snapshot vòng 2 L1 và L3: `r2_L1_T/K1/K2.csv`, `r2_L3_T/K1/K2.csv`. Mẫu QC5 chỉ lấy được từ L2 và L4.
2. L2 và L4 vòng 2 do HAN làm thay; `session.md` ghi rõ L4 chưa có kiểm độc lập.
3. 60 cuboid trong `qc5.csv` đều để `ambiguous_pending=1` vì chưa có kiểm camera/Side/Top/Front từ người kiểm.
4. 24 frame trong `qc5-frames.csv` mới ghi trạng thái quét, chưa có phát hiện vật thiếu hộp hay hộp ma đã xác nhận.
5. Audit L3 vòng 1 và L2 K2 vòng 1 chưa khép đủ để chốt lỗi cá nhân.
6. Các đề xuất đổi guideline chưa được Coach duyệt; nhóm vẫn áp dụng guideline v0.
7. Chưa có số Gold của Coach để đối chiếu bộ K2.

## Những gì đã có căn cứ

- Mẫu 60 cuboid đúng hạn ngạch, mỗi dòng có frame, box ID, lớp, khoảng cách tính từ tọa độ thật, `occluded`, và số điểm LiDAR trong hộp (L2 đo trực tiếp từ PCD).
- Nhật ký quét frame đủ 24 frame với trạng thái thiếu bằng chứng theo từng phần việc.
- Đo phụ trợ cho các ca khó: số điểm trong hộp và ước lượng mặt đường cục bộ cho 12 ca L2/L3, lưu ở `local/huyen_lidar_evidence.md`.

## Điều kiện để đổi quyết định

- **Release:** đủ 60 cuboid đã được người kiểm xác nhận trên camera; sweep đủ 24 frame với kết luận rõ; không còn E5 nặng chưa xử lý; có ít nhất một lượt kiểm độc lập cho mỗi phần việc; bộ K2 đã khóa và khớp với bộ Coach so Gold.
- **Rework:** frame sweep phát hiện E5 nặng hoặc hộp ma đã xác nhận; hoặc tỷ lệ lỗi trong mẫu vượt ngưỡng nhóm đã thống nhất; hoặc nhiều cuboid sai lớp/hướng/đáy/kích thước.

## Các ca cần xác nhận trước tiên

L3: `#5425` (`s01f32`), `#5765` (`s03f10`), `#5764` (`s03f57`), `#5471` (`s02f28`), `#5527` (`s03f57`), `#5557` (`s04f52`).
L2: `15892`/`15904` (`s01f09`), `15968` (`s02f45`), `15995`/`16003` (`s03f44`), `5666` (`s05f46`).
L4: `16812` (`s03f18`), `16831`/`16833` (`s04f04`), `16864` (`s05f17`), `16866` (`s03f18`).

## Giới hạn

Quyết định HOLD dựa trên hồ sơ hiện có; không thay cho kiểm tra nội dung, không xác nhận số lỗi trong lô và không thay thế nghiệm thu QC5 thực địa.

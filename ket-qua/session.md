# Session — Day 24 Cuboid Chain

## 1. Thông tin nhóm

- Mã nhóm: 03181
- Thành viên: HOA, HAN, PHONG, HUYEN
- Số thành viên: 4
- Ngày thực hiện: 10/12/2026

## 2. Dữ liệu

- Nguồn: Data-VF từ các bài Lab trước.
- Tổng số sequence: 5.
- Tổng số frame ban đầu: 300.
- Số frame lựa chọn: 24.
- Tỷ lệ lấy mẫu: 8%.
- Số phần việc: 4.
- Số frame mỗi phần việc: 6.

## 3. Phương pháp chọn dữ liệu

Nhóm sử dụng Stratified Sampling theo sequence và vị trí frame trong sequence. Mỗi sequence được chia thành bốn khoảng chỉ số frame. Mỗi khoảng lấy một frame, sau đó phân bổ cho bốn thành viên.

Mỗi thành viên nhận ít nhất một frame từ mỗi sequence và một frame bổ sung, tổng cộng sáu frame. Danh sách được kiểm tra tính tồn tại, định dạng BIN và trùng lặp trước khi tạo lịch.

- Seed lựa chọn nội bộ: 3181.
- Công cụ: scripts/select_frames.py.
- SHA256 danh sách frame: [Điền kết quả terminal].
- Số frame trùng: [Điền kết quả kiểm tra].
- Kiểm tra độ khó và phân bố class: [Điền kết quả kiểm tra camera/LiDAR].
- Xác nhận danh sách với Coach: [Điền trạng thái].

## 4. Phân bổ frame

| Phần việc | Thành viên | Số frame |
|---|---|---:|
| L1 | HOA | 6 |
| L2 | HAN | 6 |
| L3 | PHONG | 6 |
| L4 | HUYEN | 6 |
| Tổng | | 24 |

Danh sách frame chi tiết được lưu trong schedule.csv.

## 5. Môi trường

- Python máy HOA: 3.12.10.
- CVAT Server máy HOA: 2.83.0.
- CVAT SDK máy HOA: 2.83.0.
- check_setup máy HOA: PASS.
- PointPillars: [Điền cấu hình và kết quả selftest].
- Môi trường các thành viên còn lại: [Điền sau khi xác nhận].

## 6. Quy trình kiểm chéo

- Vòng 1: schedule.csv, guideline V0.
- Vòng 2: schedule_r2.csv, guideline V1 và Auto QC.
- Hai vòng sử dụng cùng tác giả và cùng danh sách frame.
- Vòng 2 đảo thứ tự K1 và K2.
- Snapshot được lưu riêng sau từng lượt.
- Không đưa dữ liệu thô, ảnh camera, BEV hoặc Gold lên repository công khai.

## 7. Làm việc từ xa và giữ ID hộp

Nhóm làm từ xa nên không sang máy tác giả được. Task được chuyền giữa các máy bằng bản backup CVAT (Actions → Backup Task) qua kênh riêng của nhóm; tệp backup chứa dữ liệu VF nên không commit.

- Khi khôi phục backup trên máy khác, CVAT cấp ID mới cho mọi hộp, nên snapshot của người kiểm không còn chung ID với lượt trước.
- Sau mỗi lượt K1 và K2, người kiểm xuất snapshot vào `local/cvat_raw/`, rồi chạy `scripts/remap_ids.py` so với snapshot lượt ngay trước (K1 so `_T`, K2 so `_K1`). Script ghép một-một theo frame, lớp và khoảng cách tâm BEV ≤ 1,0 m, trả lại ID của lượt trước; hộp không ghép được giữ ID CVAT và được in ra để kiểm tay.
- Bảng đối chiếu ID CVAT → ID gốc nằm trong `ket-qua/id_maps/map_<snapshot>.csv`. Audit lead dùng bảng này để đổi `box_id` trong dòng nhật ký về ID gốc trước khi gộp.
- Mỗi lần đổi ID được kiểm bằng cách đối chiếu thay đổi giữa hai snapshot với dòng nhật ký của lượt đó. Ví dụ L1 K1: 97 hộp T, 95 hộp K1 ghép đủ; 4 hộp sửa và 2 hộp xóa khớp đúng 6 dòng nhật ký.
- Tác giả làm trên task gốc của mình nên snapshot `r0` và `_T` giữ nguyên ID CVAT.
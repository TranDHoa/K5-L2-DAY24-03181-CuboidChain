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
# Tin nhắn cần gửi để đóng HOLD · Nhóm 03181

> Các tin nhắn dưới đây đã soạn sẵn. Gửi đúng người và chỉ đánh dấu hoàn thành khi nhận được file/bằng chứng thực tế.

## 1. Gửi HAN — gom snapshot/audit vòng 2

HAN ơi, nhóm đang còn HOLD vì thiếu bộ snapshot vòng 2 L1 và audit/snapshot thực tế chưa đủ. Nhờ HAN gửi:

1. `r2_L1_T.csv`, `r2_L1_K1.csv`, `r2_L1_K2.csv` nếu đã thực hiện; nếu chưa có lượt nào, xác nhận rõ `chưa thực hiện`, không tạo file kế thừa giả.
2. ZIP/backup hoặc task/job CVAT tương ứng và SHA-256 snapshot.
3. Audit vòng 2 L1, ghi đúng người thực hiện.
4. Xác nhận L2 vòng 2: T/K1/K2 thực tế đều do HAN làm thay như `session.md` ghi, và cho biết Coach đã chấp nhận ngoại lệ chưa.
5. Các ca L2 còn mở: `s02f13/16759`, `s03f44/16772`, `s03f44/16773` — gửi quyết định camera/LiDAR hoặc ghi rõ ca nào cần Coach phân xử.
6. Nếu HAN thực hiện QC5 thay HUYEN, gửi đủ mẫu tối thiểu 60 cuboid, frame sweep và quyết định QC; nếu chưa làm thì xác nhận chưa làm.

Không cần gửi dữ liệu thô camera/PCD lên repo công khai; chỉ gửi snapshot CSV, audit và ghi chú bằng chứng cần thiết.

## 2. Gửi PHONG — hoàn thiện L3 và L1 kiểm

PHONG ơi, nhóm cần đóng phần thiếu L3/L1 vòng 2. Nhờ PHONG xác nhận và gửi:

1. L3 T vòng 2: đã kiểm đủ 6 frame chưa? Nếu rồi, xuất `r2_L3_T.csv`, ghi audit/cờ và gửi SHA-256.
2. L3 K1 vòng 2: ai thực hiện? Nếu PHONG hoặc HAN thực hiện, xuất `r2_L3_K1.csv` và audit đúng người.
3. L1 K1 vòng 2: đã thực hiện chưa? Nếu rồi, xuất `r2_L1_K1.csv` và audit.
4. Các ca L3 cần chốt: `#5425`, `#5764`, `#5765`, ứng viên xe xa `s01f32`, ứng viên xe nhỏ `s05f37`, và các cờ E2 `#5471`, `#5527`, `#5557`.
5. Chạy `checks.py` và `script_eval.py --round 2` sau khi đủ snapshot.
6. Cập nhật trạng thái ĐX-01..03 chỉ theo quyết định thật của Coach; chưa duyệt thì giữ guideline v0.

Nếu lượt nào chưa làm, ghi rõ `chưa thực hiện`, không đổi tên snapshot vòng 1 thành vòng 2.

## 3. Gửi HOA — xác nhận L1 và vai trò vòng 2

HOA ơi, nhờ xác nhận:

1. L1 vòng 2 T/K1/K2 thực tế ai đã làm?
2. Có đủ `r2_L1_T.csv`, `r2_L1_K1.csv`, `r2_L1_K2.csv` và audit không?
3. Nếu chưa làm, xác nhận rõ các lượt còn thiếu để nhóm ghi đúng vào `session.md`.
4. L4 K2 vòng 2 theo lịch là HOA, nhưng `session.md` ghi HAN làm thay; nhờ xác nhận Coach/nhóm có chấp nhận ngoại lệ này không.

## 4. Gửi Coach — xin quyết định để đóng HOLD

Coach ơi, nhóm 03181 hiện đang HOLD. Nhờ Coach xác nhận bằng văn bản:

1. Có chấp nhận các lượt HAN làm thay ở L2 và L4 vòng 2 không?
2. Có cho phép dùng bộ snapshot hiện có dù thiếu lượt độc lập không, hay phải làm bổ sung?
3. ĐX-01, ĐX-02, ĐX-03: đề xuất nào được duyệt, người duyệt và ngày duyệt?
4. Các ca L2 `s02f13/16759`, `s03f44/16772`, `s03f44/16773` quyết định giữ/sửa/xóa/chờ phân xử là gì?
5. Các ca L4 `16812`, `16831`, `16833`, `16864`, `16866` quyết định cuối là gì nếu nhóm chưa có đủ góc camera/LiDAR?
6. Coach cung cấp số Gold: F1 theo lớp, ca ngược đầu, sai đáy, sai kích thước.
7. Xác nhận hạn nộp và có chấp nhận quyết định `HOLD` do thiếu dữ liệu hay không.

## 5. Tin nhắn HUYEN tự xác nhận với nhóm

Mình xác nhận đã hoàn thành tác giả L4 vòng 1 và có snapshot L2 K2/L3 K1 vòng 1, nhưng hai audit đó chưa khép đầy đủ. Mình chưa nhận các lượt HAN làm thay là kết quả cá nhân. Mình phụ trách nghiệm thu QC5; sẽ cập nhật QC5 sau khi nhóm khóa đủ bộ snapshot K2, có mẫu tối thiểu 60 cuboid, frame sweep và quyết định Coach cho các ca mơ hồ.

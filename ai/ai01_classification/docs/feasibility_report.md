Feasibility Report - AI-01 Ticket Classification (Gate G0)

1. Mục tiêu bài toán
Phân loại tự động ticket Helpdesk:
- Gán đa nhãn (multi-label) theo taxonomy có version.
- Gợi ý mức độ ưu tiên (Priority P1-P4) và điều phối queue.
- Tuân thủ bảo mật: private note ẩn hoàn toàn với requester; AI chỉ được đọc khi có ACL rõ ràng (G0-DEC-10).

2. Nguồn dữ liệu & Quyền sử dụng
- Nguồn dữ liệu: TBD - dự kiến dùng ticket nội bộ đã ẩn danh (internal anonymized) hoặc tập public có license phù hợp.
- Quyền sử dụng (License / Consent): TBD - chỉ sử dụng khi có xác nhận từ owner dự án / nhóm.
- Xử lý PII: Bắt buộc che email, số điện thoại, URL/token trước khi đưa vào huấn luyện; tuyệt đối không dùng dữ liệu giả để train chính thức.

3. Số mẫu độc lập & Data Floor (Ngưỡng dữ liệu tối thiểu)
- Số mẫu thực tế hiện có: 0 mẫu ticket thật (chưa bàn giao tập dữ liệu thật).
- Data floor tối thiểu để bắt đầu G1: Tối thiểu 300-500 ticket độc lập đã gán nhãn chuẩn (hoặc tối thiểu 50 mẫu / nhãn đối với các nhãn chính) để chia tập train/val/test có ý nghĩa thống kê.
- Chia tập dự kiến: 70% Train / 15% Validation / 15% Test (theo thời gian hoặc stratified).

4. Baseline nghiệp vụ Helpdesk đang áp dụng
- Taxonomy: có version (v1.0-draft), hỗ trợ đa nhãn.
- Lịch SLA: Asia/Ho_Chi_Minh, Thứ 2-Thứ 6 (08:00-12:00 và 13:00-17:00).
- Mục tiêu SLA (Response / Resolution - giờ làm việc): P1 (1/8), P2 (4/16), P3 (8/40), P4 (16/80).
- Pause & Escalation: Pause khi Waiting for requester sau public request; escalation 50% / 80% / 100%.
- Reopen: Cho phép mở lại ticket cũ trong 5 ngày làm việc (bắt buộc có lý do).

5. Blocker hiện tại (Lý do chưa train model ở G0)
- Blocker 1 (Dữ liệu): Chưa chốt nguồn dữ liệu thật và quyền sử dụng (TBD).
- Blocker 2 (Taxonomy): Đang chờ nhóm chốt G0-DEC-01 (định nghĩa nhãn, owner taxonomy, mapping sang queue).
- Blocker 3 (SLA / Bảo mật / Reopen): Đang chờ nhóm chốt G0-DEC-02 đến G0-DEC-13 (đặc biệt G0-DEC-10 về quyền AI đọc private note).
- Trạng thái G0: Đã hoàn thiện đủ 4 tài liệu đặc tả; chưa tạo dữ liệu giả và chưa train model cho đến khi gỡ xong các blocker trên.

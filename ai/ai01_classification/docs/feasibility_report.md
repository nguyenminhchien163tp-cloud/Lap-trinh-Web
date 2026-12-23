# Feasibility Report – AI-01 Ticket Classification

- Owner: Nguyễn Minh Chiến
- Gate: G0 (Tuần 1)
- Ngày lập: 2026-12-23

## 1. Phạm vi bài toán
- **Input:** `title`, `body`, `product_context` tại thời điểm tiếp nhận ticket.
- **Target:** `issue_type` (multi-label) và `assigned_group` (single-label queue).
- **Quyền hạn:** Chỉ đề xuất để dispatcher xác nhận; không tự đặt SLA, không tự phân công vượt quyền, không gọi API bên thứ ba.

## 2. Nguồn dữ liệu & Pháp lý
- **Nguồn dự kiến:** Chờ chốt tại buổi họp G0 cùng Nhóm trưởng (Quân).
- **License / PII:** Không đưa PII hoặc tài liệu khách hàng thật lên repo/dịch vụ ngoài; chỉ dùng nguồn có license/consent hợp lệ.
- **Độc lập mẫu:** Mỗi dòng là 1 ticket độc lập tại thời điểm tiếp nhận (loại bỏ lịch sử trao đổi sau đó để tránh leakage).

## 3. Kiểm tra Data Floor
- **Yêu cầu tối thiểu:** 2.000 đối tượng độc lập (`AI_REQUIREMENTS_STANDARD.md`).
- **Trạng thái G0:** Chưa xác nhận / Chưa đủ dữ liệu gán nhãn. Không tạo số liệu giả; nếu thiếu dữ liệu sẽ báo cáo trực tiếp tại G0 để xin phương án/ngoại lệ.

## 4. Phần cứng & Môi trường
- **Môi trường:** Local-only (train/infer/eval nội bộ).
- **Cấu hình máy:** `<Điền RAM / GPU nếu có>`

## 5. Rủi ro chính
- **Class imbalance:** Áp dụng class weights / focal loss; theo dõi PR-AUC lớp hiếm.
- **Data leakage:** Split theo nguồn/nhóm và `time cutoff`, chạy `leakage audit` ở G1.
- **Unknown/OOD:** Dùng nhãn `unknown_ood` và calibration threshold.

## 6. Mục cần chốt tại G0
1. Nguồn dữ liệu chính thức và license.
2. Taxonomy chính thức (`tax_v1.0`) khớp với DB/API của hệ thống Helpdesk.
3. Hướng xử lý nếu nguồn dữ liệu chưa đạt sàn 2.000 mẫu.

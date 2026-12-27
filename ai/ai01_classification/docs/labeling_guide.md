# Labeling Guide – AI-01 Ticket Classification

- Taxonomy version: `tax_v1.0-draft`
- Owner: Nguyễn Minh Chiến

## 1. Quy tắc gán nhãn
- **Input hợp lệ:** Chỉ đọc `title`, `body`, `product_context` tại thời điểm tiếp nhận. Không xem nội dung phản hồi hoặc kết quả xử lý sau đó.
- **Ground truth:** Nhãn do con người (dispatcher) xác nhận.
- **`issue_type` (multi-label):** Gán 1 hoặc nhiều nhãn nếu ticket nêu nhiều lỗi độc lập.
- **`assigned_group` (single-label):** Chọn 1 team tiếp nhận ban đầu phù hợp nhất.

## 2. Danh mục nhãn dự kiến (`issue_type`)
| Mã nhãn | Định nghĩa | Ví dụ | Phân biệt |
| :--- | :--- | :--- | :--- |
| `login_auth` | Lỗi đăng nhập, quên mật khẩu, 2FA/SSO | "Không nhận được OTP" | Khác với `permission` |
| `permission` | Lỗi phân quyền truy cập chức năng/dữ liệu | "Báo 403 khi mở báo cáo" | — |
| `bug_ui_api` | Lỗi hiển thị, crash, API 500, sai logic | "Bấm Lưu bị treo trang" | — |
| `billing_sla` | Hóa đơn, gia hạn, gói dịch vụ, SLA | "Sai số tiền hóa đơn" | — |
| `feature_request` | Yêu cầu tính năng mới, hỏi cách dùng | "Cách xuất báo cáo tuần" | — |
| `unknown_ood` | Thiếu thông tin, rác, ngoài phạm vi | "Hỗ trợ gấp giúp em" | Không đoán mò |

## 3. Xử lý mẫu mơ hồ và audit
- Ticket không đủ dữ kiện gán `unknown_ood`, chuyển hàng đợi mặc định để dispatcher kiểm tra.
- Mẫu khó/mơ hồ ghi chú lại để rà soát chéo ở G1; mọi chỉnh sửa định nghĩa nhãn phải tăng version taxonomy (`tax_v1.1`, ...).

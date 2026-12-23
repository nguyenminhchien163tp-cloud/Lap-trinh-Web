# Experiment Protocol – AI-01 Ticket Classification

- Owner: Nguyễn Minh Chiến
- Gate: G0 (Draft)

## 1. Bài toán & Ràng buộc
- **Input:** `title`, `body`, `product_context` tại thời điểm tiếp nhận.
- **Target:** `issue_type` (multi-label) và `assigned_group` (single-label queue).
- **Môi trường:** Local-only. Không dùng API bên thứ ba cho train/infer/embed/eval.

## 2. Chia dữ liệu (Split & Leakage)
- Split theo nguồn/nhóm kết hợp `time cutoff` để tránh leakage.
- Tỷ lệ: Train 70% / Validation 15% / Test 15%.
- Lưu IDs tại `splits/ai01_split_ids_v1.csv`, kiểm tra duplicate/near-duplicate ở G1.

## 3. Mô hình so sánh (cùng split/input)
1. Baseline 1: `TF-IDF + Logistic Regression`
2. Baseline 2: `Keyword routing`
3. Model đề xuất: Fine-tune `text encoder` multi-label (lưu train code, config, seed, checkpoint/adapter, checksum).

## 4. Ablation (tối thiểu 2)
1. Có vs. không xử lý class imbalance (class weights / focal loss).
2. Ngưỡng mặc định (0.5) vs. calibration threshold + reject `unknown_ood`.

## 5. Metrics & Kiểm thử
- Phân loại: Macro-F1, Recall từng lớp, PR-AUC lớp hiếm.
- Calibration/Abstain: Brier Score, ECE, Coverage/Abstention rate.
- Error analysis: slices khó, tối thiểu 20 lỗi model thực tế.
- Integration test: tối thiểu 30 ca (accept/reject, abstain, model down, clean checkout).

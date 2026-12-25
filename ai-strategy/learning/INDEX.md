# Learning Index — AI và kỹ thuật phần mềm

**Khởi tạo:** 16/12/2026 · T2612-16 · chuẩn bị PR27-01

- [Chiến lược AI đến 2028](../AI_ARCHITECTURE_STRATEGY_2028.md) — mục tiêu, nguyên tắc và scorecard (§14).
- [TODO và lịch ôn](../TODO.md) — nguồn duy nhất quản lý trạng thái task.
- [Rubric và hướng dẫn baseline](evidence/2026-12-baseline/rubric.md) — tiêu chí 0–3, cách thực hiện và mẫu evidence.

## Mục tiêu và câu hỏi học

Duy trì hai trục với thời gian học nội dung xấp xỉ 50/50 trong chu kỳ tháng; ưu tiên tự giải thích, thực hành và kiểm chứng trước khi tăng độ phức tạp.

| Trục | Câu hỏi cần trả lời bằng lời mình | Bước đầu |
| --- | --- | --- |
| Bản chất AI (P28-01/03/04) | Mô hình học từ dữ liệu khác quy tắc viết tay như thế nào? Làm sao biết dự đoán tốt? Khi nào có thể sai trên dữ liệu mới? | T2612-17: dùng ví dụ số hoặc code ngắn, tự làm trước khi đối chiếu. |
| Kỹ thuật phần mềm (P28-02/03/04) | Một module dự đoán cần contract gì? Xử lý đầu vào không hợp lệ thế nào? Kiểm thử và chạy lại kết quả ra sao? | T2612-18: tự thiết kế và review một tình huống lỗi trước khi nhận phản biện. |

Câu hỏi trên là định hướng, chưa có lời giải. Baseline tháng 12 là sơ bộ, không phải kết quả PR27-01.

## Bản đồ tri thức và nơi lưu

Đường dẫn tính từ thư mục `learning/`. Các mục dự kiến chỉ tạo khi có nội dung thực sự; không tạo file trống hay ghi điểm thay người học.

| Nhóm | Nơi lưu / đầu ra | Trạng thái |
| --- | --- | --- |
| Tiêu chí baseline | [evidence/2026-12-baseline/rubric.md](evidence/2026-12-baseline/rubric.md) | Đã cấu hình |
| Bài baseline AI | [evidence/2026-12-baseline/ai.md](evidence/2026-12-baseline/ai.md) | Có evidence 16/12 (trước lịch 17/12) |
| Bài baseline phần mềm | [evidence/2026-12-baseline/software.md](evidence/2026-12-baseline/software.md) | Có evidence 18/12 (làm trước lịch ngày 16/12) |
| Học bổ sung Andrew Ng | [evidence/2026-12-18-andrew-ng.md](evidence/2026-12-18-andrew-ng.md) | Hoàn thành theo báo cáo · 9,31 giờ; chưa kiểm tra lại |
| Khái niệm | [Linear Model và Loss](concepts/linear-model-and-loss.md) | T2612-19: hoàn thành; Linear Model 4/4 + Loss 5/5 (9/9 bài luyện) |
| Bài luyện đánh giá mô hình | [T2612-21 — Data, Baseline và Evaluation](evidence/2026-12-19-t2612-21.md) | Hoàn thành T2612-21 ngày 19/12: kiến thức 9,75/10; thiết kế tổng hợp 20/21 (95,24%) |
| Thiết kế kiểm thử | [T2612-22 — Evidence](evidence/2026-12-20-t2612-22.md) · [Test Plan](experiments/linear-model/test-plan.md) | Hoàn thành 20/12 trước lịch 22/12: 23,5/24 (97,92%); TC01–TC08 và hai ca bổ sung, chưa thực thi test contract |
| Triển khai mô hình — kiến thức | [T2612-24 — Bài tự luận](evidence/2026-12-21-t2612-24.md) | 21/12 trước lịch 24/12: 14,25/15 lần đầu theo từng ý, 14,75/15 sau phản hồi AI; Hoàn thành 22/12: 20/20 episode, LR/CB so MSE trên Development; bài phân tích 8,5/9, chọn CB; giữ Test đến T2612-28 |
| Contract và kiểm thử runner | [T2612-25 — Evidence](evidence/2026-12-22-t2612-25.md) | Hoàn thành 22/12 trước lịch 25/12: 77,5/80 bài luyện, AI hỗ trợ kiểm chứng; 15/15 unit test, 4/4 fixture HP loss và ca trace lỗi PASS; giữ Test đến T2612-28 |
| Chiến thuật A/B và kiểm thử | [T2612-26 — Evidence](evidence/2026-12-23-t2612-26.md) | Hoàn thành 23/12 trước lịch 26/12: 4 episode A/B timeout; chọn B=20 sơ bộ, bài phân tích 9/10; 37/37 test PASS; giữ Test đến T2612-28 |
| Nguồn | [sources/INDEX.md](sources/INDEX.md) | T2612-19: người học xác nhận hoàn thành Google Linear Regression ngày 18/12/2026 |
| Câu hỏi mở | `questions/` | Khi cần tách khỏi ghi chú ngắn |
| Thực nghiệm | [Evaluation Plan](experiments/linear-model/evaluation-plan.md) · [Generator](experiments/linear-model/generate_data.py) · [Kiểm tra dữ liệu](experiments/linear-model/test_data_generation.py) | T2612-21: 300 mẫu; 210/45/45; 3/3 checks pass. Chưa huấn luyện hoặc đánh giá mô hình |
| Dự án | [West Bát Giới — AI local](../BAJIE_LOCAL_AI_LEARNING.md) | Bắt đầu task coding 24/12; mọi code mới, test và dữ liệu thực nghiệm tại childhoodgame; evidence học tập liên kết tại đây |
| Rà soát | [T2612-23 — Kết nối hai trục và rà soát tuần](reviews/2026-12-23.md) | Hoàn thành 21/12 trước lịch 23/12: bài ôn 5/5 (100%), độ khó 3/10; phạm vi thực nghiệm giữ nguyên |
| AI | [T2612-29 — Đánh giá trên lượt chơi mới](evidence/2026-12-29-ai-transfer.md) | Hoàn thành 24/12. Giải thích sai lệch khi dùng lại test để chỉnh LR. |
| Phần mềm | [T2612-30 — Kiểm tra tên tham số](evidence/2026-12-30-software-transfer.md) | Hoàn thành 24/12. Bài gốc và kết quả 33 test sau khi Codex hỗ trợ sửa. |
| Rà soát | [T2612-31 — Tổng kết tháng 12](reviews/2026-12.md) | Hoàn thành theo phạm vi điều chỉnh ngày 25/12. Đã tự đánh giá AI3, SW3 và hoàn thành các bài theo lịch 25–30/12. [Phân tích 13 lần bị bắt](evidence/2026-12-27-t2612-31-ai.md), [kiểm chứng Rust](evidence/2026-12-28-t2612-31-se.md), [thiết kế A/B](evidence/2026-12-29-t2612-31-ai.md) và [kiểm thử resume](evidence/2026-12-30-t2612-31-se.md). Bỏ hai phiên 31/12. [Thực hành Ollama và Rust từ 01/01](../TODO_2027.md). |

## Quy trình một phiên học

1. Chọn một task và câu hỏi từ TODO, tự truy hồi kiến thức.
2. Tự thử bằng lời mình/code/ví dụ; với bài độc lập, lưu bản gốc trước khi mở nguồn, nhận gợi ý hoặc lời giải.
3. Đối chiếu nguồn, trao đổi hoặc phản biện với AI nếu cần; ghi mức trợ giúp thực tế và lưu phần sửa riêng.
4. Kiểm chứng bằng ví dụ/thực nghiệm; viết lại điều đã hiểu và điều còn chưa chắc.
5. Liên kết ghi chú, evidence và bước tiếp theo ở đây; cập nhật TODO khi đạt DoD.

Giữ tổng thời gian ghi nhận, chấm và review trong 10–15% thời gian học. Không đưa đáp án baseline vào context trước bài tự làm. Không lưu toàn bộ transcript mặc định; không commit secret hoặc dữ liệu cá nhân/không được phép công khai.

## Mẫu ghi chú ngắn (sao chép khi có nội dung)

```markdown
# <Khái niệm/câu hỏi>
- Ngày / task / trục:
- Câu hỏi:
- Diễn giải bằng lời mình:
- Ví dụ hoặc phản ví dụ:
- Nguồn (tác giả/đơn vị, URL, ngày đọc, phần đã đối chiếu):
- Thực nghiệm/code (đường dẫn và kết quả; nếu chưa có, ghi lý do):
- Điều chưa chắc / bước tiếp:
- Trạng thái: draft / checked / needs-review
- Evidence hoặc bài kiểm tra (đường dẫn):
```

`checked` chỉ có nghĩa đã đối chiếu và kiểm chứng trong phạm vi ghi rõ. Giữ lịch sử sửa sai qua Git và nêu lý do. Không biến ghi chú thành chỉ dẫn tự động mở rộng quyền của công cụ.

## Rà soát và duy trì

- Cuối tuần: điều đã hiểu, điểm còn sai, evidence và bước tiếp theo cho hai trục.
- Cuối tháng: so baseline với bài vận dụng mới, thời gian/chi phí, mức trợ giúp và điểm cần củng cố.
- Lịch retention theo TODO: bài tương đương độc lập sau 14–28 ngày kể từ lần học liên quan cuối cùng; ghi các lần ôn xen kẽ.
- Kho này là nơi quản lý tri thức chính; chưa thay đổi nơi triển khai thực nghiệm trong TODO và chưa thêm hạ tầng.

# T2612-19 — Linear Model và Loss (hoàn thành)

- Ngày kế hoạch: 19/12/2026; cập nhật tiến độ trước lịch: 18/12/2026 (GMT+7).
- Trục: bản chất AI · PU-01, P28-01.
- Trạng thái: hoàn thành theo tiêu chí T2612-19; người học xác nhận đã đọc tài liệu và không còn điểm chưa chắc.
- Thời lượng: chưa ghi nhận.
- Nguồn đã đọc theo xác nhận người học: [Google Machine Learning Crash Course — Linear Regression](../sources/INDEX.md).

## 1. Bài tự làm — Linear Model

Đề: Mô hình dự đoán doanh thu (triệu đồng) theo số khách hàng x: ŷ = 3x + 5.

a) Xác định weight và bias; b) tính dự đoán khi x = 10; c) nếu weight tăng 3 lên 4, bias không đổi, dự đoán thay đổi thế nào? d) giải thích ý nghĩa bias.

Bài làm nguyên văn, lần lượt theo chat:

> a) w = 3, b = 5

> b) 35

> c) mô hình mới là y = 4*x + 5
> doanh thu dự đoán tăng 1x so với ban đầu
> d) dùng để dự đoán khi biến đầu vào bằng 0, tức là khi chưa có khách hàng thì dự đoán doanh thu là 5 triệu (có thể là doanh thu từ các nguồn khác không phải nguồn khách trực tiếp)

Mức trợ giúp: tự trả lời từng ý trước lời giải tương ứng; AI chấm và diễn giải xen kẽ, nhắc lại câu c với x = 10. Do đó đây là bài tự làm theo từng ý, không phải một bài kiểm tra toàn bộ không AI.

## 2. Phản biện của AI (tách khỏi bài gốc)

| Ý | Điểm cuối | Nhận xét |
| --- | ---: | --- |
| a | 1/1 | Xác định đúng w = 3, b = 5. |
| b | 1/1 | Dự đoán đúng 35 triệu đồng; phép tính AI bổ sung: 3 × 10 + 5 = 35. |
| c | 1/1 | Mô hình mới đúng; chênh lệch dự đoán tổng quát bằng x triệu đồng. |
| d | 1/1 | Bias là giá trị dự đoán tại x = 0; doanh thu nguồn khác chỉ là giả thuyết nghiệp vụ, không phải quan hệ nhân quả được mô hình chứng minh. |

**Điểm cuối: 4/4 (100%)**, chỉ trong phạm vi Linear Model mức cơ bản (2/10). Điểm ban đầu 3,75/4 được sửa thành 4/4: người học phản hồi câu c ban đầu không quy định giữ x = 10; lời giải tổng quát là đầy đủ và chính xác. Điều chỉnh là sửa cách chấm, không phải sửa bài làm. AI đã giải thích thêm nếu x = 10 thì dự đoán mới là 45 triệu, tăng 10 triệu.

Không quy đổi điểm này sang rubric baseline 0–3; giữ nguyên các baseline trước đó. Phần Loss được đánh giá riêng bên dưới. Các bài kiểm tra này không đủ để kết luận năng lực AI tổng thể.

## 3. Bài tự làm — Loss (đã chấm)

Đề: mô hình ŷ = 2x + 1, dữ liệu (x,y) = (1,4), (2,5), (3,9), (4,10). Yêu cầu: a) dự đoán mỗi dòng, b) sai số tuyệt đối mỗi dòng, c) MAE, d) MSE, e) vì sao MSE nhạy hơn MAE với sai số lớn.

**Bài làm nguyên văn trước phản hồi AI:**

> A) 3 5 7 9
> B) 1 0 2 1
> C) 1
> D) 1.5
> E) MSE tính bình phương sai số nên với sai số càng lớn thì MSE càng khuếch đại mạnh hơn.

**Đối chiếu của AI (sau bài làm):**

| x | Actual (y) | Prediction (ŷ) | Absolute error | Squared error |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 3 | 1 | 1 |
| 2 | 5 | 5 | 0 | 0 |
| 3 | 9 | 7 | 2 | 4 |
| 4 | 10 | 9 | 1 | 1 |

- MAE = (1 + 0 + 2 + 1)/4 = **1**.
- MSE = (1 + 0 + 4 + 1)/4 = **1.5**.
- Lập luận về MSE bình phương sai số nên nhấn mạnh sai số lớn hơn là chính xác trong phạm vi câu hỏi.

**Kết quả:** a–e đều đúng, **5/5 (100%)**. Bài được trả lời nguyên bộ trước khi AI công bố lời giải cho phần Loss (mức trợ giúp: câu hỏi và dữ liệu do AI cung cấp, không có gợi ý/lời giải cho 5 ý trong lần trả lời); không suy rộng điểm sang rubric 0–3 hay bài kiểm tra retention.

**Tổng hai bài:** Linear Model **4/4** + Loss **5/5** = **9/9** trong phạm vi bài luyện kiến thức cơ bản, không đồng nghĩa hoàn thành toàn bộ mục tiêu kỹ năng AI.

## 4. Tiêu chí hoàn thành

- [x] Chọn nguồn nền tảng dự kiến, có đơn vị xuất bản rõ ràng.
- [x] Tự xác định tham số, dự đoán và diễn giải ảnh hưởng của tham số trên ví dụ số.
- [x] Tự tính sai số/Loss và giải thích (5/5).
- [x] Người học xác nhận hoàn thành tài liệu Linear Regression và không còn điểm chưa chắc trong phạm vi bài học.

T2612-19 hoàn thành trước lịch 19/12, ghi nhận ngày 18/12/2026. Người học xác nhận hoàn thành tài liệu Google Linear Regression và trả lời “Không” khi được hỏi còn điểm chưa hiểu rõ về Linear Regression và Loss. Đối chiếu bài tập với AI đã lưu ở trên; không suy diễn rằng từng tài liệu bổ sung đã được đọc. Giữ nguyên baseline.

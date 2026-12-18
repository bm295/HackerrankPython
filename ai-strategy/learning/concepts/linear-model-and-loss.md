# T2612-19 — Linear Model và Loss (bản nháp)

- Ngày kế hoạch: 19/12/2026; cập nhật tiến độ trước lịch: 18/12/2026 (GMT+7).
- Trục: bản chất AI · PU-01, P28-01.
- Trạng thái: draft / đang thực hiện, chưa đạt DoD.
- Thời lượng: chưa ghi nhận.
- Nguồn dự kiến: [Google Machine Learning Crash Course](../sources/INDEX.md); chưa xác nhận người học đã đọc hoặc tự đối chiếu.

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

Không quy đổi điểm này sang rubric baseline 0–3; giữ nguyên các baseline trước đó. Chưa đủ bằng chứng về khả năng tính loss hoặc năng lực AI tổng thể.

## 3. Bước tiếp — Loss (chưa trả lời)

Đề mới: ŷ = 2x + 1. Dữ liệu thực tế:

| x | y |
| ---: | ---: |
| 1 | 4 |
| 2 | 5 |
| 3 | 9 |
| 4 | 10 |

- [ ] a) Tính prediction từng dòng.
- [ ] b) Tính sai số tuyệt đối từng dự đoán.
- [ ] c) Tính MAE.
- [ ] d) Tính MSE.
- [ ] e) Giải thích vì sao MSE nhạy hơn MAE với sai số lớn.

Chưa có bài làm hoặc điểm Loss; không lưu lời giải trước khi người học tự trả lời.

## 4. Tiêu chí hoàn thành

- [x] Chọn nguồn nền tảng dự kiến, có đơn vị xuất bản rõ ràng.
- [x] Tự xác định tham số, dự đoán và diễn giải ảnh hưởng của tham số trên ví dụ số.
- [ ] Tự tính sai số/Loss và giải thích.
- [ ] Xác nhận phần tài liệu đã đọc, đối chiếu và ghi điểm còn chưa chắc.

T2612-19 vẫn chưa hoàn thành.

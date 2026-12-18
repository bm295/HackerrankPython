# Rubric baseline sơ bộ — tháng 12/2026

**Ngày thiết lập:** 16/12/2026 · T2612-16 · phiên bản dự thảo 0.1

Cơ sở: [Chiến lược AI 2028, §14 — Scorecard](../../../AI_ARCHITECTURE_STRATEGY_2028.md#14-scorecard) · [Learning Index](../../INDEX.md) · [TODO](../../../TODO.md).

Mục đích: nhận diện lỗ hổng của người học trước khi nhận trợ giúp; không chấm năng lực từ nội dung AI tạo. Chưa có điểm baseline hay ngưỡng tiến bộ.

## Bài đánh giá và tiêu chí

| Trục / ngày | Phạm vi bài tự làm | Tiêu chí cần quan sát |
| --- | --- | --- |
| AI · T2612-17 · 17/12 | Phân biệt quy tắc viết tay với mô hình học từ dữ liệu, đánh giá dự đoán và nêu một tình huống mô hình sai; dùng ví dụ số hoặc code ngắn | AI1: giải thích cơ chế bằng lời mình; AI2: lập luận và ví dụ về chất lượng dự đoán; AI3: nhận diện giới hạn/điều kiện mô hình sai |
| Phần mềm · T2612-18 · 18/12 | Thiết kế hàm/module nhận dữ liệu số, trả dự đoán; tự review một đầu vào không hợp lệ | SW1: contract, ví dụ đầu vào/đầu ra; SW2: nhận diện lỗi và hành vi xử lý; SW3: kiểm thử có ý nghĩa và khả năng tái lập |

Đây là phạm vi và tiêu chí, không phải đáp án. Không chuẩn bị lời giải hay test có kết quả mong đợi thay người học trước bài tự làm.

## Thang điểm theo từng tiêu chí

| Điểm | Mô tả (theo chiến lược §14) |
| --- | --- |
| 0 | Chưa làm hoặc không giải thích được. |
| 1 | Làm được một phần, còn sai trọng yếu. |
| 2 | Làm đúng bài quen và giải thích được lý do. |
| 3 | Vận dụng được vào bài mới, đồng thời phân tích giới hạn hoặc trade-off. |

Chấm từng tiêu chí bằng evidence có thể xem lại. Nếu chưa có bài làm thì ghi **chưa đánh giá**, không ghi 0 thay cho dữ liệu thiếu. Nếu bài không có biến thể mới thì chưa đủ evidence cho mức 3. Không cộng điểm thành một điểm trí tuệ; không quy đổi thành phần trăm tiến bộ. Ngưỡng tiến bộ chỉ chốt sau khi baseline có kết quả, trước chu kỳ tiếp theo.

## Cách thực hiện

1. Mở phạm vi bài tập và mẫu evidence; không mở lời giải, nguồn hướng dẫn hay gợi ý AI trước bài độc lập.
2. Tự làm, ghi ngày, thời lượng và mức trợ giúp thực tế. Lưu bản gốc trước khi nhận hỗ trợ; giữ nguyên bản gốc trong các commit tiếp theo.
3. Đối chiếu nguồn và nhờ AI phản biện sau khi đã lưu. Ghi nguồn, nhận xét, điều hiểu sai và phần sửa trong mục riêng.
4. Đề xuất điểm cho từng tiêu chí của **bản gốc** kèm lý do và vị trí evidence; người học kiểm tra lại. Nếu chấm bản sửa, ghi riêng mức trợ giúp, không thay điểm độc lập.
5. Ghi điểm cần củng cố, bước tiếp theo và giới hạn của phép so sánh. Bài vận dụng cuối tháng và retention tháng 1 lưu riêng; đối chiếu phạm vi/độ khó và mức trợ giúp.

Mức trợ giúp: `independent` (không AI/gợi ý/lời giải), `hint` (gợi ý), `explanation` (giải thích/phản biện), `solution` (lời giải/code trực tiếp). Ghi trung thực mức cao nhất và nguồn trợ giúp từng phần nếu khác nhau. Nếu dùng trợ giúp trước khi lưu bài gốc, không gọi kết quả đó là baseline độc lập; dùng bài tương đương mới khi phù hợp.

## Mẫu evidence (chỉ tạo file khi có bài làm)

Dùng cùng mẫu cho `ai.md` và `software.md`; có thể ghi ngắn hơn nếu vẫn đủ evidence. Mọi điểm hiện tại đều chưa đánh giá.

```markdown
# <Task ID> — <Trục / bài>
- Ngày thực hiện:
- Câu hỏi hoặc đề bài:
- Thời lượng học / ghi nhận:
- Mức trợ giúp trước khi lưu bản gốc:
- Commit/đường dẫn bản gốc (nếu có code):

## Bản tự làm (giữ nguyên sau khi lưu)
<Bài làm thực tế, code, ví dụ/kết quả, điều chưa biết>

## Đối chiếu sau khi lưu
- Nguồn, ngày đọc và phạm vi đối chiếu:
- Mức trợ giúp và nội dung trợ giúp:
- Điều phát hiện / sửa (không sửa ngược bản gốc):

## Đánh giá riêng bản gốc
| Tiêu chí | Điểm 0–3 hoặc chưa đánh giá | Evidence / lý do |
| --- | --- | --- |

- Điểm bản sửa nếu cần (ghi riêng, kèm mức trợ giúp):
- Điều đã hiểu / chưa hiểu:
- Bước học tiếp theo:
```

## Trạng thái tại thời điểm thiết lập (16/12)

Chỉ có cấu trúc và rubric do AI hỗ trợ thiết lập trong T2612-16. Chưa thực hiện T2612-17/18, chưa có bài gốc, kết quả thực nghiệm hay điểm người học.

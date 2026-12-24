# T2612-29 · Vận dụng kiến thức AI ngày 24/12/2026

## Đề bài

Nếu xem kết quả 3 lượt `test`, rồi chỉnh LR để giảm MSE và chấm lại trên chính 3 lượt đó, bạn còn có thể dùng điểm mới để đánh giá khả năng dự đoán trên lượt chơi chưa từng thấy không? Vì sao?

## Bài gốc do người học gửi

**Không.** Khi bạn xem kết quả của 3 lượt `test` rồi dùng chúng để chỉnh LR, các lượt đó đã trở thành dữ liệu tinh chỉnh mô hình. Chấm lại trên cùng 3 lượt chỉ cho biết LR khớp với chúng đến đâu. MSE giảm có thể do mô hình thích nghi với đặc điểm riêng của 3 lượt này, trong khi sai số trên lượt chơi mới vẫn giữ nguyên hoặc tăng.

Để đánh giá khả năng dự đoán trên lượt chưa từng thấy, hãy **chốt LR sau khi tinh chỉnh**, rồi đo MSE của cả LR và CB trên **cùng một tập lượt chơi mới**, chưa được dùng để chọn hay chỉnh mô hình.

## Đối chiếu sau khi lưu bài gốc

Codex đưa ra tình huống và in lại số liệu 3 lượt test theo yêu cầu. Người học gửi câu trả lời trước khi Codex nhận xét bài này. Các buổi trước đã thảo luận về việc giữ riêng tập test.

**Kết luận đúng.** Dùng kết quả test để chỉnh LR khiến ba lượt này tham gia vào việc chọn mô hình. MSE tính lại trên chúng có thể thấp hơn do LR thích nghi với các lượt đã xem. Cách người học đề xuất là chốt LR rồi so sánh LR và CB trên cùng tập mới, độc lập với bước chọn và chỉnh mô hình.

**So với [baseline AI3](2026-12-baseline/ai.md).** Bài đầu tháng nhận diện dữ liệu thiếu đại diện nhưng chưa giải thích đầy đủ vì sao kết quả test cao và kết quả thực tế thấp có thể cùng xảy ra. Lần này người học giải thích được cơ chế đó trong tình huống dùng lại test và đề xuất cách đánh giá phù hợp.

**Điểm cần củng cố.** Bài chưa nêu cách chọn lượt mới để đại diện cho điều kiện chơi dự kiến. Ngay cả khi không dùng lại dữ liệu, một tập quá nhỏ hoặc chỉ có một cấu hình vẫn có thể cho ước lượng thiếu ổn định. Hai bài xét nguyên nhân khác nhau, nên chỉ ghi nhận khả năng vận dụng trong tình huống này. Không quy đổi thành điểm tiến bộ hoặc retention.

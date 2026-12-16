# T2612-17 — Baseline sơ bộ về bản chất AI

- Ngày kế hoạch: 17/12/2026.
- Ngày thực hiện và ghi nhận: 16/12/2026 (làm trước lịch; theo ngày phiên chat).
- Trục: AI · P28-01/04 · chuẩn bị PR27-01.
- Phương pháp: hỏi đáp trong chat; lưu từng câu trả lời trước khi nhận trợ giúp cho chính câu đó, sau đó đối chiếu và phản biện riêng.
- Thời lượng học/ghi nhận: không có số liệu ghi nhận, không ước lượng.
- Tiêu chí: [Rubric baseline 0–3](rubric.md).
- Nguồn bản gốc: phiên chat đánh giá T2612-17; các đoạn trích dưới đây giữ nguyên văn (kể cả lỗi gõ). Không có code hoặc thực nghiệm chạy thật; ví dụ số là bài tập giả định.

## 1. Bản tự làm trước trợ giúp từng câu

### AI1 — Bản chất của việc học

Đề: Mô hình học từ dữ liệu khác với chương trình sử dụng các quy tắc do lập trình viên viết sẵn như thế nào? Hãy đưa ra một ví dụ.

**Câu trả lời nguyên văn:**

> Câu 1: tôi không biết đáp án. Hãy gợi ý

Mức trợ giúp ở lần này: `independent`. Người học xác nhận chưa biết, sau đó mới yêu cầu gợi ý.

### AI2 — Chất lượng dự đoán

Đề: Làm thế nào để biết một mô hình AI đang dự đoán tốt? Hãy giải thích bằng lời của bạn và đưa ra một ví dụ cụ thể. Có thể tiếp tục sử dụng bài toán phân biệt chó và mèo.

**Câu trả lời nguyên văn:**

> Là khi kết quả của mô hình đúng như kỳ vọng, hoặc đúng thực tế. Ví dụ nói đúng ạn nào chó ảnh nào mèo.

Mức trợ giúp trước khi trả lời câu này: không có gợi ý riêng về cách đo (ghi `independent` theo từng câu); đã học AI1 trước đó.

### AI3 — Giới hạn của mô hình

Đề: Một mô hình phân biệt chó và mèo đạt Accuracy 99% trên tập kiểm tra, nhưng khi triển khai thực tế giảm còn 60%. Tại sao điều này có thể xảy ra? Giải thích và cho ví dụ.

**Câu trả lời nguyên văn:**

> Nguyên nhân: do tập dữ liệu để train quá ít để cover được hết dữ liệu thật, hoặc do nhãn chưa đầy đủ và thuật toán chọn sai. Ví dụ trong lúc train thì chỉ toàn ảnh chó nhưng dữ liệu thật thì có rất nhiều mèo

Mức trợ giúp: không nhận gợi ý riêng cho AI3 trước câu trả lời (`independent` theo từng câu), nhưng trước đó đã nghe giải thích AI2 về dữ liệu mất cân bằng và phân bố dữ liệu. Vì vậy đây không phải phép đo độc lập hoàn toàn của cả bộ câu hỏi.

## 2. Đối chiếu và học sau khi lưu từng bản tự làm trong chat

### AI1 — Sau gợi ý

Mức trợ giúp: `hint` — Haibara đưa tình huống nhận diện chó/mèo, minh họa quy trình rule-based và supervised learning, hỏi ai xác định quy luật, sửa gì khi sai và vai trò dữ liệu. Đây là gợi ý khá rõ, có sơ đồ và đặc điểm hai cách tiếp cận.

**Câu trả lời nguyên văn:**

> Với rule base, dev là người quyết định. Nếu dev sai cần phải thay đổi rule hoặc dev tự mình nhận thức lại từ dữ liệu để tạo ra rule mới.
> Với ML, dựa vào thuật toán của ML, data và nhãn, huấn luyện data để đưa ra kết quả. Nếu kết quả sai cần đánh nhãn lại hoặc thêm data để train. ML đưa quyết định xuyên suốt.

Nhận xét: phân biệt được dev viết rule và việc học từ dữ liệu có nhãn trong supervised learning; hiểu được hai hướng can thiệp khi dự đoán sai. Cần hiểu rõ rằng thuật toán huấn luyện xác định tham số của mô hình, còn mô hình đã học thực hiện inference; việc sửa lỗi cần dựa vào nguyên nhân, không mặc định chỉ thêm dữ liệu/đổi nhãn. Con người vẫn quyết định mục tiêu, dữ liệu, thuật toán và cách dùng kết quả.

Sau câu trả lời, Haibara giải thích training/inference và các nguyên nhân khác như đặc trưng, cấu hình và generalization; chưa có thêm bài vận dụng được chấm.

### AI2 — Sau giải thích và bài vận dụng

Mức trợ giúp: `explanation` — Haibara giải thích ground truth, tập ảnh chưa từng dùng để huấn luyện, công thức Accuracy bằng 90/100 và cảnh báo Accuracy cao không đủ khi phân bố dữ liệu lệch.

Câu hỏi bổ sung: Tập kiểm tra có 95 ảnh chó, 5 ảnh mèo; mô hình luôn dự đoán chó. Accuracy là bao nhiêu? Có phải mô hình tốt không? Vì sao?

**Câu trả lời nguyên văn:**

> Theo ví dụ này, accuracy là 95% nhưng không thể kết luận được mô hình này tốt hay không. Vì có thể mô hình này không đoán được bất cứ gì về mèo

Nhận xét: đúng 95/100 = 95% và nhận diện hạn chế của chỉ số tổng thể trong biến thể mất cân bằng. Với giả thiết luôn dự đoán chó, recall chó = 95/95 = 100%, recall mèo = 0/5 = 0%; không phải chỉ có khả năng bỏ sót mèo mà chắc chắn bỏ sót cả 5 ảnh. Cần luyện confusion matrix, precision, recall, F1 và cách chọn metric theo mục tiêu. Điểm 3/3 ở biến thể này là có trợ giúp nền tảng, không phải kết quả độc lập hay bằng chứng retention.

### AI3 — Phản biện sau trả lời

Mức trợ giúp sau bài: `explanation` — Haibara nêu distribution shift, sampling bias, overfitting, data leakage và lưu ý rằng tập kiểm tra cũng có thể thiếu tính đại diện.

Nhận xét: đã nhận diện một số nguyên nhân đúng, nhất là dữ liệu thiếu đại diện và thiếu lớp mèo; số lượng ít không tự động là nguyên nhân (tính đại diện và điều kiện thu thập quan trọng). Chưa giải thích được đồng thời vì sao test đạt 99% nhưng production chỉ 60%. Ví dụ hợp lý là test cũng lệch về chó, còn production có phân bố khác. Có các nguyên nhân khác như thiết kế đánh giá sai hoặc leakage; chưa có dữ liệu để kết luận nguyên nhân thật. Không có câu trả lời sau giải thích của người học, nên không chấm lại AI3.

## 3. Đánh giá theo rubric

| Tiêu chí | Bản tự làm (theo từng câu) | Bản sau hỗ trợ | Kết quả tốt nhất ghi nhận trong chat | Evidence / lý do |
| --- | ---: | ---: | ---: | --- |
| AI1 — Cơ chế học | 0/3 | 2/3 (hint) | 2/3 | §1 AI1: tự xác nhận chưa biết; §2: phân biệt hai cách, chưa có vận dụng mới/giới hạn đầy đủ. |
| AI2 — Chất lượng dự đoán | 1/3 | 3/3 (explanation) | 3/3 | §1: có ground truth, thiếu cách đo và kiểm tra; §2: tính đúng và phân tích biến thể class imbalance. |
| AI3 — Giới hạn | 2/3 | Chưa đánh giá lại | 2/3 | §1: có nguyên nhân và ví dụ nhưng thiếu giải thích kết quả test; §2: chỉ có nhận xét AI. |

**Tổng hợp theo yêu cầu người học:** điểm độc lập ghi nhận trong chat **3/9** (0 + 1 + 2); kết quả tốt nhất **7/9** (2 + 3 + 2).

Giữ nguyên các điểm đã thông báo ở phiên chat; không chấm lại hay giả định AI3 đã cải thiện. Hai tổng chỉ là cách tóm tắt ba điểm thành phần theo yêu cầu, không phải điểm trí tuệ hoặc phần trăm tiến bộ theo rubric. 7/9 trộn hai bài sau trợ giúp và một bài độc lập theo câu; không thể so sánh trực tiếp với 3/9 để kết luận tiến bộ độc lập. AI2/AI3 thực hiện sau hỗ trợ ở câu trước, nên baseline chỉ là sơ bộ. Chưa có bài kiểm tra mới hoàn toàn độc lập hay đo retention.

## 4. Nguồn đối chiếu sau phiên trả lời

Các nguồn dưới đây được trợ lý truy xuất và đối chiếu ngày 16/12/2026 sau khi người học đã trả lời; chưa có bằng chứng người học đã tự đọc/kiểm chứng. Không dùng nguồn này để sửa nội dung câu trả lời nguyên văn.

| Nguồn (đơn vị: Google for Developers) | Phạm vi đối chiếu |
| --- | --- |
| [Introduction to ML — Supervised learning](https://developers.google.com/machine-learning/intro-to-ml/supervised) | Dữ liệu có nhãn, đặc trưng, tham số, mục tiêu học, đánh giá và inference (AI1). |
| [ML Crash Course — Classification metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=en) | Accuracy, recall, precision, F1 và hạn chế khi lớp mất cân bằng (AI2). |
| [ML Crash Course — Dividing datasets](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) | Tách train/validation/test, kiểm tra đại diện và tránh trùng dữ liệu (AI2/AI3). |
| [ML Crash Course — Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) | Generalization, độ phức tạp mô hình và khác biệt giữa dữ liệu đánh giá/thực tế (AI3). |

## 5. Nhận xét và lỗ hổng cần củng cố

- Điểm mạnh: trực giác về chất lượng và tính đại diện của dữ liệu; tiếp thu nhanh hạn chế của Accuracy sau giải thích.
- AI1: training/inference, model parameters, learning algorithm và loss; phân biệt supervised learning với ML nói chung.
- AI2: ground truth, train/validation/test; accuracy, precision, recall, F1; mục tiêu đánh giá và nhược điểm dataset mất cân bằng.
- AI3: generalization, overfitting, sampling bias, distribution shift và data leakage; giải thích chênh lệch giữa test và production thay vì chỉ liệt kê nguyên nhân.
- Bước tiếp: T2612-18 (baseline phần mềm), sau đó T2612-19 (mô hình tuyến tính và loss), T2612-21 (thiết kế dữ liệu/baseline/metric); ưu tiên các lỗ hổng trên khi học, giữ lịch TODO. Tại bài vận dụng/retention dùng đề tương đương nhưng khác ví dụ và không có gợi ý; lưu kết quả riêng.

## 6. Definition of Done

- [x] Có bản trả lời nguyên văn từng câu trước trợ giúp riêng cho câu đó, gồm cả việc chưa biết AI1; ghi giới hạn thứ tự trợ giúp.
- [x] Có phần trả lời sau trợ giúp riêng, ghi mức trợ giúp rõ ràng.
- [x] Có đối chiếu nguồn, nhận xét và lỗ hổng cần học.
- [x] Không sửa ngược bài gốc và không gán kết quả chưa đo.

Baseline AI sơ bộ đủ đầu ra cho T2612-17; không đồng nghĩa hoàn thành baseline phần mềm, PR27-01 hoặc chứng minh tiến bộ độc lập.

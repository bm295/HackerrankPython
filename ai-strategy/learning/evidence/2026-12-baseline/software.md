# T2612-18 — Baseline sơ bộ về thiết kế phần mềm

- Ngày kế hoạch: 18/12/2026.
- Thực hiện: 16/12/2026 (trước lịch, theo phiên chat); lưu vào repo ngày 18/12/2026.
- Trục: kỹ thuật phần mềm · P28-02/04 · chuẩn bị PR27-01.
- Phạm vi: module dự đoán doanh số sách của BookStore từ lịch sử bán hàng; bài thiết kế giả định, không khẳng định repo BookStore đã có module hoặc đã được triển khai.
- Rubric: [tiêu chí baseline 0–3](rubric.md).
- Thời lượng đánh giá/ghi nhận: chưa được ghi lại.
- Nguồn bài làm: phiên chat T2612-18. Các câu trả lời được lưu nguyên văn, kể cả lỗi gõ.

## 1. Bản tự làm trước phản biện từng câu

### SW1 — Interface & Contract

Đề: Thiết kế hàm/module dự đoán số sách bán vào ngày mai dựa trên lịch sử: input, output và contract với module sử dụng.

**Câu trả lời nguyên văn:**

> a) input số lượng sách bán mỗi ngày, nhãn thể loại sách, giá bán mỗi loại
> B) output số lượng dự đoán sách bán mỗi ngày trong tương lai, thể loại sách
> C) contract cần quy định kiểu dữ liệu đầu vào đầu ra, request và response giữa 2 module

Mức trợ giúp: `independent` theo câu; đề bài có bối cảnh và ba mục hỏi, chưa đưa lời giải.

### SW2 — Error Handling

Đề: Những lỗi nào có thể xảy ra khi nhận dữ liệu? Xử lý từng lỗi ra sao? Trả về gì khi không thể dự đoán đáng tin cậy?

**Câu trả lời nguyên văn:**

> A) lỗi về data type truyền vào của các giá trị, hoặc các input không phù hợp contract
> B) cần có validate về type nói chung và các vi phạm khác về contract như số lượng dữ liệu quá lớn so với tải của module dự đoán
> C) trả về các response như dữ liệu quá ít để thực hiện dự đoán, ngày yêu cầu quá xa so với khả năng dự doán

Mức trợ giúp: `independent` theo câu; đã nghe phản biện SW1 về error contract trước đó, nên có khả năng ảnh hưởng.

### SW3 — Testing & Reproducibility

Đề: Thiết kế test case; với cùng dữ liệu mà dự đoán hôm nay 100 cuốn, ngày mai 120 cuốn thì kiểm tra nguyên nhân nào? Lưu/kiểm soát gì để tái tạo kết quả?

**Câu trả lời nguyên văn:**

> A) test các happy case về dự đoán số lượng sách bán trong ngày xác định trong tương lai, các error handling cũng cần test
> B) kiểm tra lại test case , sau đó tracing và debug tìm root cause xem code sai hay do data lỗi
> C) lưu lại log trong quá trình tạo dữ liệu dự đoán, data đã train để tìm kiếm evidence cho reproduce

Mức trợ giúp: `independent` theo câu; đã nghe giải thích về SW1/2, chưa được gợi ý riêng về SW3.

## 2. Self-review bổ sung (sau phản biện SW1–SW3)

Đề: Trong 30 ngày dữ liệu quá khứ, 5 ngày bị thiếu. Nên từ chối dự đoán, coi doanh số các ngày đó bằng 0, hay xử lý khác? Vì sao?

**Câu trả lời nguyên văn:**

> Xử lý theo phương án khác. Xem lại thuật toán và data đầu vào xem có cải tiến được không. Tiến hành cải tiến để đạt yêu cầu, ít nhất phải đạt được dự đoán của đủ 30 ngày sắp tới.

Mức trợ giúp: `explanation` ở cấp phiên học (đã nhận phản biện SW1/2/3); không có lời giải riêng cho tình huống 5 ngày thiếu trước câu trả lời. Không dùng để tăng điểm độc lập.

## 3. Phản biện và đối chiếu riêng với bài gốc

- **SW1 — 2/3:** Input và output có ý nghĩa, có kiểu dữ liệu/request/response. Thiếu ngữ nghĩa và đơn vị, thời điểm/ngày mục tiêu, phạm vi lịch sử, điều kiện trước/sau, xử lý lỗi. Hai module có thể cùng hiểu giá là kiểu decimal nhưng khác đơn vị tiền tệ. Khi thiết kế tiếp cần một ví dụ request/response có giá trị cụ thể và điều kiện chấp nhận rõ.
- **SW2 — 2/3:** Có validation, giới hạn tải và khả năng từ chối khi dữ liệu hoặc horizon không phù hợp. Cần phân biệt lỗi schema/semantics, lỗi tài nguyên, model chưa sẵn sàng, và chất lượng dự đoán không đạt. Retry chỉ với lỗi tạm thời và có giới hạn; không giả vờ thành công nếu thiếu căn cứ dự đoán. Nêu error code và hành vi caller/fallback một cách tường minh trong thiết kế tiếp.
- **SW3 — 2/3:** Có happy case, error path, tracing/debug, log và dữ liệu train. Cần test chất lượng mô hình trên dữ liệu đánh giá riêng, baseline/metric, phiên bản code/data/model, feature/schema, cấu hình/seed, môi trường thực thi, snapshot input và ngày mục tiêu. Cùng dữ liệu không đảm bảo cùng kết quả nếu model hoặc tham số thay đổi; seed cũng không tự bảo đảm tính tất định trên mọi nền tảng.
- **Self-review:** Không mặc định ngày thiếu là doanh số 0 là hướng tốt. Chưa có tiêu chí chọn khôi phục dữ liệu, ước lượng dữ liệu thiếu hay từ chối. Dữ liệu thiếu và dự đoán 30 ngày tương lai là hai vấn đề khác nhau. Chỉ điền 0 khi xác nhận thực tế là 0; ưu tiên phục hồi dữ liệu; nếu ước lượng thì ghi phương pháp/giả định và đánh giá tác động; từ chối/cảnh báo nếu không đủ điều kiện. Đủ 30 điểm dự đoán không đồng nghĩa đáng tin cậy.

Các nhận xét do AI đưa sau bài gốc. Người học chưa có bản sửa được chấm lại. Ví dụ về tiền tệ và các phương án xử lý trên là phần phản biện, không phải câu trả lời do người học viết.

Nguồn đối chiếu được trợ lý truy xuất ngày 18/12/2026, sau phiên trả lời; chưa có bằng chứng người học đã đọc:
- [Google for Developers, ML Crash Course — Deployment testing](https://developers.google.com/machine-learning/crash-course/production-ml-systems/deployment-testing): kiểm thử input, chất lượng model, tích hợp và khả năng tái lập (SW2/3).
- [Baseline AI](ai.md): đối chiếu tiêu chí đánh giá chất lượng dự đoán và giới hạn dữ liệu; không gộp bài có trợ giúp vào bài độc lập.

## 4. Kết quả theo rubric

| Tiêu chí | Điểm tự làm theo câu | Bản sau trợ giúp | Lý do/evidence |
| --- | ---: | --- | --- |
| SW1 | 2/3 | Chưa đánh giá lại | §1: xác định đúng input/output/kiểu dữ liệu, thiếu cam kết ngữ nghĩa và ràng buộc. |
| SW2 | 2/3 | Chưa đánh giá lại | §1: nhận diện lỗi/validation/giới hạn horizon; thiếu xử lý phân loại cụ thể. |
| SW3 | 2/3 | Chưa đánh giá lại | §1: test/debug/log/dữ liệu, thiếu quản lý phiên bản và test chất lượng. |

Giữ nguyên điểm đã chấm trong chat: **6/9**. Self-review ghi nhận định tính, không tăng điểm. Do hỏi tuần tự có phản biện xen kẽ, đây là điểm sơ bộ theo từng câu chứ không phải phép đo hoàn toàn không AI của cả bộ câu hỏi.

## 5. Đối chiếu và phạm vi học tiếp

| Trục | Điểm thành phần độc lập theo câu | Tóm tắt |
| --- | --- | ---: |
| AI | 0, 1, 2 | 3/9 |
| Software Engineering | 2, 2, 2 | 6/9 |

Tổng 9/18 chỉ là tóm tắt điểm đã thông báo, không phải điểm trí tuệ hay mức tiến bộ. Hai trục có bài khác nhau, không suy rộng thành đo năng lực toàn diện. Kết quả tốt nhất AI 7/9 gồm trợ giúp, giữ riêng.

Ưu tiên tháng 12:
1. AI: cơ chế học, tham số/loss, training/inference, chia tập, đánh giá mô hình, generalization và leakage (T2612-19/21/24/26/28).
2. Thiết kế: contract schema + semantics, validation/error responses và dữ liệu thiếu (T2612-20/22/25).
3. Kiểm thử/tái lập: metric độc lập, baseline, phiên bản dữ liệu/code/model, cấu hình, seed, môi trường và phân tích lỗi (T2612-22–28).
4. Kiểm chứng qua bài mới không gợi ý ở T2612-29/30 và retention theo TODO. Giữ cấu trúc hai trục; phiên học bổ sung AI có thể ưu tiên lỗ hổng mà không đổi trọng số cả chu kỳ.

## 6. Definition of Done

- [x] Có thiết kế gốc mô tả input, output và contract (ví dụ trường dữ liệu trong ngữ cảnh BookStore).
- [x] Có ca lỗi và cách xử lý sơ bộ; có self-review một tình huống thiếu dữ liệu.
- [x] Có bài tự làm tách phần phản biện, mức trợ giúp và điểm cần củng cố.
- [x] Đối chiếu với baseline AI và xác định phạm vi học tiếp theo.

Không có code chạy, test thực tế hoặc kết quả triển khai ở bước này; ví dụ giá trị input/output cụ thể còn thiếu trong bản gốc và phải hoàn thiện ở T2612-20. T2612-18 là baseline sơ bộ, chưa hoàn thành PR27-01.

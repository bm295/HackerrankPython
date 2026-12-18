# Roadmap và danh sách công việc AI

**Cập nhật 18/12/2026 · Kế hoạch từ 16/12/2026**

Cơ sở: [Chiến lược AI đến 2028 — phiên bản 1.0.0](AI_ARCHITECTURE_STRATEGY_2028.md). Các task dưới đây là kế hoạch; trạng thái hoàn thành được cập nhật khi có evidence. Chỉ đánh dấu hoàn thành khi có đầu ra và evidence tương ứng.

## 1. Roadmap tháng 12/2026

Mục tiêu tháng: vận hành một chu kỳ học có AI hỗ trợ, từ baseline đến thực nghiệm và đánh giá độc lập, để chuẩn bị cho PR27-01. Hai trục khởi động:

- **Bản chất AI:** mô hình học từ dữ liệu, loss, chia tập và khả năng khái quát hóa.
- **Kỹ thuật phần mềm:** contract đầu vào/đầu ra, kiểm thử, xử lý lỗi và khả năng chạy lại thực nghiệm.

| Giai đoạn | Thời gian | Task | Kết quả cần có | Liên kết chiến lược |
| --- | --- | --- | --- | --- |
| Khởi động và baseline | 16–18/12 | T2612-16 đến T2612-18 | Kho tối thiểu, bài làm độc lập và rubric sơ bộ cho hai trục | PA-02/05; chuẩn bị PR27-01 |
| Học nền tảng gắn với thiết kế | 19–23/12 | T2612-19 đến T2612-23 | Ghi chú có nguồn, câu hỏi còn mở, thiết kế thực nghiệm và kiểm thử | PU-01/02/04; P28-01/02 |
| Thực nghiệm tích hợp | 24–28/12 | T2612-24 đến T2612-28 | Một mô hình nhỏ có baseline, contract, test, cách chạy và phân tích lỗi | PA-01/04; P28-01/02/04 |
| Kiểm tra và chuyển tiếp | 29–31/12 | T2612-29 đến T2612-31 | Bài vận dụng mới, review tháng, lịch retention và kế hoạch tháng 1 | P28-03/04; PR27-01 |

Thực nghiệm khởi động dùng dữ liệu số tự tạo và mô hình tuyến tính nhỏ. Quy mô chỉ phục vụ hiểu nguyên lý; kết quả không đại diện cho hiệu quả trên dữ liệu thực tế. Không cần RAG, agent hoặc dịch vụ trả phí trong phạm vi tháng này.

## 2. Cách thực thi

- Mỗi ngày có một task chính. Khi quá tải, thu nhỏ đầu ra hoặc dời task và các phụ thuộc; giữ nguyên ID, ghi ngày mới và lý do.
- Phân bổ nội dung hai trục xấp xỉ 50/50 trên cả chu kỳ. Ghi nhận, chấm và rà soát gói gọn trong 10–15% thời gian học; giảm biểu mẫu nếu vượt khung.
- Với bài baseline hoặc bài độc lập, lưu bản tự làm trước khi nhận gợi ý; phần sửa sau AI lưu riêng. Không đưa đáp án đánh giá vào kho kiến thức trước khi làm bài.
- Evidence tối thiểu: ngày thực hiện, task, bài làm/code/kết quả, mức trợ giúp và một nhận xét về điều hiểu hoặc chưa hiểu. Dùng rubric 0–3 trong chiến lược; chưa đặt điểm tiến bộ trước baseline.
- Đường dẫn đầu ra bên dưới đều tính từ `ai-strategy/` và là **file dự kiến cần tạo khi thực hiện task**. Không tạo bản trống chỉ để đánh dấu hoàn thành.
- TODO là nơi quản lý task và lịch ôn; `learning/INDEX.md` là bản đồ tri thức. Kết quả tháng 12 là chuẩn bị, chưa đồng nghĩa PR27-01 đã hoàn tất.

## 3. Task từ 16/12 đến 31/12/2026

- [x] **T2612-16 · 16/12 — Khởi tạo chu kỳ học và cấu trúc tối thiểu.**

  Tạo chỉ mục, nơi lưu evidence và mẫu ghi chú ngắn; xác định câu hỏi học của hai trục và rubric baseline, chưa chuẩn bị lời giải. Phụ thuộc: không có. Liên kết: PA-02/05, PR27-01.

  **Đầu ra:** `learning/INDEX.md` và `learning/evidence/2026-12-baseline/rubric.md`. **Hoàn thành khi:** tìm được mục tiêu, nơi lưu bài và tiêu chí đánh giá từ chỉ mục; cấu trúc dùng lại được cho task kế tiếp.

  **Evidence 16/12:** [Learning Index](learning/INDEX.md) và [rubric baseline](learning/evidence/2026-12-baseline/rubric.md) chứa mục tiêu/câu hỏi hai trục, nơi lưu bài, mẫu ghi chú/evidence và tiêu chí 0–3. Cấu trúc và rubric do AI hỗ trợ thiết lập; chưa có bài làm, điểm baseline hoặc lời giải. T2612-17/18 vẫn chưa thực hiện.

- [x] **T2612-17 · 17/12 — Đo baseline sơ bộ về bản chất AI.**

  Tự giải thích sự khác nhau giữa quy tắc viết tay và mô hình học từ dữ liệu, cách biết mô hình dự đoán tốt, và một tình huống mô hình có thể sai. Dùng ví dụ số hoặc code ngắn để bộc lộ cách hiểu; sau đó đối chiếu nguồn và phân tích cùng AI. Phụ thuộc: T2612-16. Liên kết: P28-01/04, PR27-01.

  **Đầu ra:** `learning/evidence/2026-12-baseline/ai.md`. **Hoàn thành khi:** có bài gốc trước trợ giúp, phần đối chiếu riêng và danh sách điểm cần học; phần chưa biết được ghi rõ, không sửa ngược bài gốc.

  **Evidence 16/12 (thực hiện trước lịch 17/12):** [Baseline AI](learning/evidence/2026-12-baseline/ai.md) — nguyên văn bài tự làm theo từng câu, phần hỗ trợ và đối chiếu nguồn riêng; điểm độc lập ghi nhận 0/3, 1/3, 2/3 (tóm tắt 3/9); kết quả tốt nhất 2/3, 3/3, 2/3 (tóm tắt 7/9, có trợ giúp và không phải điểm tiến bộ). Đã nêu giới hạn đo và lỗ hổng cần củng cố; T2612-18 chưa thực hiện.

- [x] **T2612-18 · 18/12 — Đo baseline sơ bộ về thiết kế phần mềm.**

  Tự thiết kế một hàm hoặc module nhận dữ liệu số và trả dự đoán: xác định contract, lỗi có thể xảy ra, cách kiểm thử và cách chạy lại. Tự review một trường hợp đầu vào không hợp lệ, rồi mới nhận phản biện từ AI. Phụ thuộc: T2612-16, T2612-17. Liên kết: P28-02/04, PR27-01.

  **Đầu ra:** `learning/evidence/2026-12-baseline/software.md`. **Hoàn thành khi:** có thiết kế gốc, ví dụ đầu vào/đầu ra, ca lỗi và điểm cần củng cố; đối chiếu hai baseline để chốt phạm vi học tháng này.

  **Evidence (thực hiện 16/12, lưu 18/12):** [Baseline Software Engineering](learning/evidence/2026-12-baseline/software.md) — nguyên văn SW1–SW3 và self-review, phản biện riêng, điểm 2/3 mỗi tiêu chí (tóm tắt 6/9), giới hạn đánh giá và phạm vi học tiếp. Hai trục đã có baseline sơ bộ; chưa hoàn thành PR27-01.

- [x] **T2612-19 · 19/12 — Học mô hình tuyến tính và loss.**

  Chọn một nguồn nền tảng có tác giả hoặc đơn vị xuất bản rõ; tự diễn giải tham số, dự đoán và loss bằng một ví dụ số, rồi dùng AI kiểm tra lập luận. Phụ thuộc: T2612-17. Liên kết: PU-01, P28-01.

  **Đầu ra:** `learning/concepts/linear-model-and-loss.md` và nguồn trong `learning/sources/INDEX.md`. **Hoàn thành khi:** tự tính được dự đoán và sai số cho ví dụ, giải thích vai trò tham số, ghi rõ điểm chưa chắc cùng nguồn đối chiếu.

  **Evidence hoàn thành (18/12, trước lịch 19/12):** [Ghi chú và bài tự làm](learning/concepts/linear-model-and-loss.md) — Linear Model **4/4**, Loss **5/5**, tổng **9/9** trong phạm vi bài tập cơ bản; đã ghi nguyên văn câu trả lời, phép tính MAE = 1, MSE = 1, nhận xét về độ nhạy sai số và phản biện AI tách biệt. Điểm Linear Model đã được sửa hợp lý ở câu c, không thay đổi baseline cũ. [Nguồn học](learning/sources/INDEX.md): người học xác nhận hoàn thành Google Machine Learning Crash Course — Linear Regression và không còn điểm chưa hiểu rõ về Linear Regression và Loss. Đã đối chiếu bài tập với AI; đạt tiêu chí hoàn thành, đóng task. Không thay đổi baseline.

- [ ] **T2612-20 · 20/12 — Học contract và thiết kế module thực nghiệm.**

  Đọc một nguồn phù hợp về contract/kiểm thử; thiết kế các thao tác `fit` và `predict`, định nghĩa đầu vào, đầu ra, trường hợp không đủ dữ liệu và lỗi cần báo. So sánh tách module với viết tất cả trong một script. Phụ thuộc: T2612-18. Liên kết: PU-03, P28-02.

  **Đầu ra:** `learning/experiments/linear-model/design.md` và nguồn tham khảo. **Hoàn thành khi:** có ví dụ contract hợp lệ/không hợp lệ và lý do chọn cách tổ chức code.

- [ ] **T2612-21 · 21/12 — Thiết kế dữ liệu, baseline và cách đo.**

  Chuẩn bị bộ dữ liệu số tự tạo có cách sinh cố định; tách train, development và test. Chọn một metric, tính tay một ví dụ và định nghĩa baseline dự đoán hằng từ tập train. Giữ tập test cho lần kiểm tra cuối, không dùng để điều chỉnh mô hình. Phụ thuộc: T2612-19. Liên kết: PU-02, P28-01/03.

  **Đầu ra:** `learning/experiments/linear-model/evaluation-plan.md` và dữ liệu/cách sinh. **Hoàn thành khi:** giải thích được từng tập dùng để làm gì, cách tránh leakage và phép so sánh công bằng giữa mô hình với baseline.

- [ ] **T2612-22 · 22/12 — Thiết kế kiểm thử trước khi triển khai.**

  Viết các ca kiểm thử quan trọng cho contract: kết quả trên ví dụ nhỏ đã biết, dữ liệu rỗng, kích thước không khớp và cấu hình sai. Xác định sai số số học được chấp nhận và hành vi lỗi mong đợi. Phụ thuộc: T2612-20, T2612-21. Liên kết: PU-03, P28-02/04.

  **Đầu ra:** `learning/experiments/linear-model/test-plan.md`. **Hoàn thành khi:** từng ca kiểm thử gắn với rủi ro cụ thể và có kết quả mong đợi độc lập với code sắp viết.

- [ ] **T2612-23 · 23/12 — Kết nối hai trục và rà soát tuần.**

  Tự giải thích metric và chia tập ảnh hưởng thế nào đến contract, test và cách diễn giải kết quả. Chọn một hiểu nhầm quan trọng để kiểm chứng bằng ví dụ; rà soát ngắn khối lượng và mức trợ giúp. Phụ thuộc: T2612-19 đến T2612-22. Liên kết: PU-04, P28-03/04.

  **Đầu ra:** một ghi chú liên kết hai trục và `learning/reviews/2026-12-23.md`. **Hoàn thành khi:** có ví dụ nối nguyên lý với thiết kế, một vấn đề ưu tiên và phạm vi thực nghiệm đã chốt cho giai đoạn tiếp theo.

- [ ] **T2612-24 · 24/12 — Triển khai mô hình nhỏ và baseline.**

  Viết bản Python tối thiểu cho mô hình tuyến tính và baseline dự đoán hằng, ưu tiên tự viết trước khi nhờ AI review. Chạy trên train/development theo kế hoạch; chưa mở tập test. Phụ thuộc: T2612-23. Liên kết: PU-02, PA-04, P28-01.

  **Đầu ra:** code trong `learning/experiments/linear-model/` và kết quả development. **Hoàn thành khi:** code chạy được, giải thích được cách tính tham số/dự đoán và so được hai phương án bằng cùng metric.

- [ ] **T2612-25 · 25/12 — Hoàn thiện contract và kiểm thử thực thi.**

  Áp dụng thiết kế `fit`/`predict`, kiểm tra đầu vào và triển khai các ca kiểm thử đã xác định. Sửa lỗi có bằng chứng; cập nhật thiết kế nếu phát hiện giả định không phù hợp. Phụ thuộc: T2612-22, T2612-24. Liên kết: PU-03, P28-02/04.

  **Đầu ra:** code module và kiểm thử có thể chạy lại. **Hoàn thành khi:** các ca hợp lệ và ca lỗi cho kết quả mong đợi; giải thích được test bắt lỗi gì và vì sao cần nó.

- [ ] **T2612-26 · 26/12 — Thử một thay đổi và giải thích tác động.**

  Dự đoán tác động khi thay lượng dữ liệu train, rồi chạy thử với metric và development giữ nguyên. Chỉ thay một yếu tố; không điều chỉnh theo test. Phụ thuộc: T2612-24. Liên kết: PU-02, P28-01/03.

  **Đầu ra:** `learning/experiments/linear-model/results.md` gồm dự đoán, cấu hình và kết quả thực tế. **Hoàn thành khi:** phân biệt quan sát với giả thuyết, giải thích sai khác và giới hạn của thực nghiệm nhỏ.

- [ ] **T2612-27 · 27/12 — Review thiết kế và debug độc lập.**

  Tự rà soát một lỗi hoặc giả định trong pipeline, dùng test tái hiện rồi sửa; sau đó mới nhờ AI phản biện. Nếu chưa tìm thấy lỗi thật, dùng một biến thể có lỗi được gắn nhãn bài tập và giữ riêng bản chạy đúng. Phụ thuộc: T2612-25. Liên kết: PU-03, P28-02/04.

  **Đầu ra:** `learning/experiments/linear-model/error-analysis.md` và test tái hiện. **Hoàn thành khi:** chỉ ra nguyên nhân, sửa được lỗi và kiểm chứng lại; evidence tách rõ phần tự làm với trợ giúp.

- [ ] **T2612-28 · 28/12 — Chạy kiểm tra cuối và đóng gói thực nghiệm.**

  Chốt cấu hình trước khi mở test, chạy mô hình và baseline trên cùng tập test; ghi cả kết quả không tốt. Hoàn thiện README về cách chạy, dữ liệu, cấu hình, metric và giới hạn; thử chạy lại từ hướng dẫn. Phụ thuộc: T2612-25, T2612-26, T2612-27. Liên kết: PA-01/04, P28-01/02.

  **Đầu ra:** `learning/experiments/linear-model/README.md` và báo cáo kết quả. **Hoàn thành khi:** tái tạo được kết quả, giải thích được sai số và test không bị dùng để chọn cấu hình; nếu tiếp tục chỉnh sửa, ghi nhận cần bộ đánh giá mới.

- [ ] **T2612-29 · 29/12 — Kiểm tra sớm khả năng vận dụng kiến thức AI.**

  Tự giải một bài mới về loss, chia tập hoặc leakage; giải thích vì sao một kết quả tốt chưa đủ chứng minh mô hình tốt. Đối chiếu sau khi lưu bài gốc. Đây là bài vận dụng sớm, chưa phải retention sau 2–4 tuần. Phụ thuộc: T2612-28. Liên kết: P28-01/03/04.

  **Đầu ra:** `learning/evidence/2026-12-29-ai-transfer.md`. **Hoàn thành khi:** có bài làm độc lập, phần đối chiếu và nhận xét tiến bộ/điểm còn yếu so với baseline cùng giới hạn so sánh.

- [ ] **T2612-30 · 30/12 — Kiểm tra sớm khả năng thiết kế và debug.**

  Tự xử lý một yêu cầu mới về validation hoặc đường lỗi của module, nêu phương án và thêm test trước khi nhận trợ giúp. Lưu bản thay đổi và lý do lựa chọn. Phụ thuộc: T2612-28. Liên kết: P28-02/03/04.

  **Đầu ra:** `learning/evidence/2026-12-30-software-transfer.md` và thay đổi code/test liên quan. **Hoàn thành khi:** giải thích được tác động tới contract, test chạy được và evidence phản ánh đúng mức trợ giúp; chưa coi đây là kiểm tra retention.

- [ ] **T2612-31 · 31/12 — Tổng kết tháng và lập kế hoạch tháng 1.**

  Đối chiếu đầu ra hai trục, mức trợ giúp, chi phí và phần quản trị. Chọn điểm ưu tiên cho PR27-01, lập task đầu tháng 1 và chốt lịch kiểm tra retention theo lần học liên quan cuối cùng. Phụ thuộc: T2612-29, T2612-30. Liên kết: PA-03/05, PR27-01.

  **Đầu ra:** `learning/reviews/2026-12.md`, chỉ mục đã cập nhật và phần kế hoạch tháng 1 trong TODO. **Hoàn thành khi:** mọi nhận xét quan trọng có evidence, việc chưa xong có ngày mới, nội dung tháng 1 được ưu tiên và có lịch ôn trễ.

### Học bổ sung 16–18/12

- [x] **Coursera — Supervised Machine Learning: Regression and Classification (Andrew Ng)**: người học báo cáo hoàn thành, 9,31 giờ. [Evidence và nhận xét](learning/evidence/2026-12-18-andrew-ng.md). Không thay thế bài độc lập hoặc đầu ra của T2612-19–28.
- [ ] Kiểm tra lại bằng câu hỏi mới, không gợi ý; ghi riêng kết quả sau học (chưa nâng điểm baseline).
- Ưu tiên củng cố metric, chia tập, xử lý dữ liệu thiếu, model versioning và khả năng tái lập trong các task kế tiếp.

## 4. Tiêu chí kết thúc tháng

- [ ] Có baseline sơ bộ cho cả hai trục, lưu riêng bài gốc và phần sửa sau trợ giúp.
- [ ] Có ghi chú AI và thiết kế phần mềm kèm nguồn, ví dụ và câu hỏi còn mở.
- [ ] Có một thực nghiệm chạy lại được, so baseline, có test, kết quả và phân tích giới hạn.
- [ ] Có bài vận dụng độc lập mỗi trục; không gộp kết quả có trợ giúp với kết quả độc lập.
- [ ] Có review tháng, ưu tiên PR27-01 và lịch retention sau 2–4 tuần.

Nếu chưa đạt, thu nhỏ hoặc chuyển tiếp phần còn thiếu với lý do cụ thể; không đánh dấu hoàn thành dựa trên việc đã dành thời gian.

## 5. Chuyển tiếp sang tháng 1/2027

| Nội dung | Mốc dự kiến | Cách kiểm chứng |
| --- | --- | --- |
| Hoàn thiện baseline và tiêu chí tiến bộ của PR27-01 | Tuần đầu tháng 1; chốt chi tiết trong T2612-31 | Dùng evidence tháng 12, bổ sung bài tương đương còn thiếu và chốt ngưỡng trước chu kỳ mới |
| Retention trục AI | 14/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Bài tương đương không AI, cách lần học cuối 14–28 ngày; ghi lại các lần ôn xen kẽ |
| Retention trục phần mềm | 15/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Tự giải thích thiết kế và debug trên bài mới, cùng nguyên tắc 14–28 ngày |

Mốc retention là đề xuất. Nếu nội dung được học hoặc ôn lại làm thay đổi khoảng trễ, cập nhật lịch và ghi rõ điều kiện đo. Kết quả ôn trong tháng 12 không thay thế các bài kiểm tra này.

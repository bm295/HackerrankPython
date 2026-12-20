# Roadmap và danh sách công việc AI

**Cập nhật 20/12/2026 · Kế hoạch từ 16/12/2026**

Cơ sở: [Chiến lược AI đến 2028 — phiên bản 1.2.0](AI_ARCHITECTURE_STRATEGY_2028.md). Các task dưới đây là kế hoạch; trạng thái hoàn thành được cập nhật khi có evidence. Chỉ đánh dấu hoàn thành khi có đầu ra và evidence tương ứng.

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

Thực nghiệm khởi động dùng dữ liệu số tự tạo và mô hình tuyến tính nhỏ. Quy mô chỉ phục vụ hiểu nguyên lý; kết quả không đại diện cho hiệu quả trên dữ liệu thực tế. Không cần RAG, agent hoặc dịch vụ trả phí trong phạm vi tháng này. Từ 20/12 tích hợp PA-07 (S09) vào contract, kiểm thử và thực hành sửa lỗi thủ công; với PA-08 (S10), bổ sung versioning, khả năng tái lập và thiết kế chuyển đổi tương thích vào các task chưa hoàn thành. Giữ một task chính/ngày, lịch, trọng số học hiện có và toàn bộ evidence trước đó. Không triển khai agent tháng 12.

## 2. Cách thực thi

- Mỗi ngày có một task chính. Khi quá tải, thu nhỏ đầu ra hoặc dời task và các phụ thuộc; giữ nguyên ID, ghi ngày mới và lý do.
- Phân bổ nội dung hai trục xấp xỉ 50/50 trên cả chu kỳ. Ghi nhận, chấm và rà soát gói gọn trong 10–15% thời gian học; giảm biểu mẫu nếu vượt khung.
- Với bài baseline hoặc bài độc lập, lưu bản tự làm trước khi nhận gợi ý; phần sửa sau AI lưu riêng. Không đưa đáp án đánh giá vào kho kiến thức trước khi làm bài.
- Evidence tối thiểu: ngày thực hiện, task, bài làm/code/kết quả, mức trợ giúp và một nhận xét về điều hiểu hoặc chưa hiểu. Dùng rubric 0–3 trong chiến lược; chưa đặt điểm tiến bộ trước baseline.
- Đường dẫn đầu ra bên dưới đều tính từ `ai-strategy/` và là **file dự kiến cần tạo khi thực hiện task**. Không tạo bản trống chỉ để đánh dấu hoàn thành.
- TODO là nơi quản lý task và lịch ôn; `learning/INDEX.md` là bản đồ tri thức. Kết quả tháng 12 là chuẩn bị, chưa đồng nghĩa PR27-01 đã hoàn tất.

### 2.1. Hai luồng thực thi: Independent Learning và AI-assisted Engineering

| Luồng | Mục tiêu | Cách sử dụng AI | Evidence và tiêu chí hoàn thành |
| --- | --- | --- | --- |
| **Independent Learning** | Năng lực và khả năng giải thích/vận dụng độc lập của người học | Theo yêu cầu từng bài: tự làm trước khi nhận trợ giúp, lưu riêng phần có AI; đánh giá độc lập không dùng AI | Bài làm gốc, rubric, kết quả và mức trợ giúp. Trạng thái: **Learning Completed** khi đạt DoD học tập của task. |
| **AI-assisted Engineering (Practical Application — Optional)** | Chuyển kiến thức thành giá trị kỹ thuật trong repo nghiệp vụ thật | AI được phép thiết kế, viết 100% code, refactor, viết test, chạy kiểm thử và tạo PR. Con người review giải pháp, evidence, rủi ro và quyết định merge. | Repo/PR, commit merge, kết quả test/CI và giới hạn còn lại. Trạng thái: **Practical Application Completed** khi thay đổi đã được kiểm chứng trong phạm vi thực hiện và PR đã merge; ghi rõ gate chưa xác minh hoặc ngoại lệ, không suy diễn CI pass từ merge. |

- Checkbox task chính hiện tại chỉ phản ánh Learning Completed (DoD của task gốc). Practical Application là trạng thái riêng, không thay thế bài độc lập, không tự đóng task học tập; với task chưa có evidence repo thật, ghi nhận **chưa có evidence vận dụng** (hoặc **không áp dụng** nếu là task quản trị/học thuần túy). Practical Application trên repo thật là hoàn toàn tùy chọn cho mọi task, chỉ thực hiện khi người học chủ động lựa chọn và có thời gian hoặc hạn mức token AI dư dả. Không phải điều kiện hoàn thành Learning, không phải phụ thuộc của task tiếp theo, không tạo backlog bắt buộc và không trừ điểm nếu bỏ qua hoặc hoãn. Mặc định ưu tiên Independent Learning; chỉ triển khai repo thật khi người học yêu cầu. Ưu tiên bài toán nghiệp vụ có giá trị.
- Khi áp dụng repo thật, xác định phạm vi, kiểm thử và quality gate phù hợp; lưu nguồn evidence kiểm chứng được, không bỏ qua rủi ro chỉ vì AI tạo code. Nếu chưa kiểm chứng toàn bộ gate, ghi rõ phần chưa đạt/chưa chạy và việc còn mở kể cả khi người học đã quyết định merge.
- Không cộng điểm năng lực độc lập, baseline, tiến bộ hoặc retention từ code/test/PR do AI tạo hay kết quả CI. Điểm học tập và lịch đánh giá hiện có giữ nguyên; ghi mức trợ giúp của hai luồng riêng. AI-assisted Engineering không thay đổi các giới hạn bài độc lập, thực nghiệm PA-07 hoặc kế hoạch không triển khai agent tự trị tháng 12.
- Từ T2612-21 trở đi, chỉ ghi evidence Practical Application riêng khi tự nguyện thực hiện; nếu chưa thực hiện có thể ghi Optional / Not Started hoặc Deferred, không coi là thiếu DoD. Khi có evidence, ghi, theo mẫu: task · repo · PR/commit · ngày merge · kết quả kiểm thử/CI và giới hạn · mức trợ giúp AI · trạng thái. Không tự đánh dấu hoàn thành khi chưa có bằng chứng.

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

  **Practical Application Completed (20/12/2026) — bm295/BookStore:** [PR #14](https://github.com/bm295/BookStore/pull/14) đã merge vào `master` ([merge commit `0c33e9adfa5a`](https://github.com/bm295/BookStore/commit/0c33e9adfa5a1a4ff7c62e1caeb7ebec8d3269bd)). AI-assisted Engineering: hồi quy tuyến tính OLS dự báo lượng sách bán 30 ngày tiếp, API train/predict/evaluate và MAE/MSE; giữ nguyên chức năng phân loại và gợi ý giá. **Evidence kiểm thử:** theo PR, JDK 21 compile module lõi và smoke harness Java **5/5 nhóm PASS**; ví dụ dữ liệu giả lập độc lập: slope = 2, intercept = 1, dự đoán 7 và 11, thực tế 8 và 9, MAE = 1,5, MSE = 2,5. Thêm 6 unit test và 1 MockMvc API test nhưng chưa xác minh đã chạy `mvn test` trên Java 25/Maven; kiểm tra GitHub không thấy workflow/status CI cho head hoặc merge commit (20/12). **Giới hạn/gate còn mở:** chưa có bằng chứng full Maven suite pass; dữ liệu giả lập không chứng minh độ chính xác doanh số thực. Ghi nhận hoàn thành vận dụng theo PR đã merge và evidence hiện có, không coi toàn bộ gate đã đạt. Điểm Learning 9/9 và baseline giữ nguyên.

- [x] **T2612-20 · 20/12 — Học contract và thiết kế module thực nghiệm.**

  Đọc một nguồn phù hợp về contract/kiểm thử; thiết kế các thao tác `fit` và `predict`, định nghĩa đầu vào, đầu ra, trường hợp không đủ dữ liệu và lỗi cần báo. So sánh tách module với viết tất cả trong một script. Ghi các bất biến dữ liệu, trạng thái hợp lệ của `fit`/`predict` và ranh giới module; phân biệt quy tắc thiết kế, ngoại lệ có lý do và giả định chưa kiểm chứng. Tự thiết kế trước khi nhờ AI phản biện. Phụ thuộc: T2612-18. Liên kết: PU-03, P28-02/04, PA-07.

  **Đầu ra:** `learning/experiments/linear-model/design.md` và nguồn tham khảo. **Hoàn thành khi:** có ví dụ contract hợp lệ/không hợp lệ, lý do chọn cách tổ chức code và ít nhất một bất biến/quy tắc có thể kiểm tra; chỉ rõ cách kiểm chứng. **Evidence (19/12/2026):** [design.md](learning/experiments/linear-model/design.md); 20/24 lần đầu, 24/24 sau đối thoại; người học xác nhận đã đọc [Design by Contract — Eiffel](https://www.eiffel.com/values/design-by-contract/).

  **Practical Application Completed (20/12/2026) — bm295/InsuranceClaim:** [PR #29](https://github.com/bm295/InsuranceClaim/pull/29) đã merge vào `master` ([merge commit `fc982c301cf4`](https://github.com/bm295/InsuranceClaim/commit/fc982c301cf44c1e73fc5fd892b48c0351faea4a)). AI-assisted Engineering: Design by Contract cho luồng submit claim, precondition, policy invariant, kết quả bất biến, postcondition và failure atomicity của database; thêm 8 JUnit test, gồm SQLite fault injection khi ghi tài liệu. **Evidence kiểm thử:** smoke harness Java 21 **3/3 nhóm PASS** theo PR; [CI trên PR #15](https://github.com/bm295/InsuranceClaim/actions/runs/50577192827) và [CI sau merge #16](https://github.com/bm295/InsuranceClaim/actions/runs/50577405079) đều success. Log CI sau merge: `mvn --batch-mode verify`, **39/39 test PASS, 0 failure, 0 error, 0 skipped, BUILD SUCCESS**; coverage artifact đã upload. Rollback được kiểm chứng trong kịch bản SQLite đã test; không cam kết hoàn nguyên trạng thái đối tượng Claim trong bộ nhớ hoặc mọi lỗi rollback. Điểm Learning 20/24 lần đầu, 24/24 sau đối thoại và baseline giữ nguyên.

- [x] **T2612-21 · 21/12 — Thiết kế dữ liệu, baseline và cách đo.**

  Chuẩn bị bộ dữ liệu số tự tạo có cách sinh cố định; tách train, development và test. Chọn một metric, tính tay một ví dụ và định nghĩa baseline dự đoán hằng từ tập train. Giữ tập test cho lần kiểm tra cuối, không dùng để điều chỉnh mô hình. Phụ thuộc: T2612-19. Liên kết: PU-02, P28-01/03.

  **Đầu ra:** `learning/experiments/linear-model/evaluation-plan.md` và dữ liệu/cách sinh. **Hoàn thành khi:** giải thích được từng tập dùng để làm gì, cách tránh leakage và phép so sánh công bằng giữa mô hình với baseline.

  **Evidence hoàn thành (19/12/2026, trước lịch 21/12):** [Bài tự luận và thiết kế T2612-21](learning/evidence/2026-12-19-t2612-21.md) — 9,75/10 phần kiến thức; **20/21 (95,24%)** tổng hợp sau phản hồi/chấm lại. Người học chốt 300 mẫu (seed 42, X uniform, noise normal mean 0/std 1,5), split 210/45/45, baseline mean(y_train), MSE và đánh giá giữ Test độc lập. AI hiện thực hóa [script sinh dữ liệu](learning/experiments/linear-model/generate_data.py), [evaluation-plan.md](learning/experiments/linear-model/evaluation-plan.md) và ba CSV. CPython 3.12.16: **3/3 checks PASS** về reproducibility, schema/count/ID disjointness/coverage và khớp snapshot. Chưa fit LR/CB, chưa tính MSE thực nghiệm, Test dành cho T2612-28. Đạt DoD, đóng task; không thay đổi baseline/retention. T2612-22 tiếp theo.

- [x] **T2612-22 · 22/12 — Thiết kế kiểm thử trước khi triển khai.**

  Viết các ca kiểm thử quan trọng cho contract: kết quả trên ví dụ nhỏ đã biết, dữ liệu rỗng, kích thước không khớp và cấu hình sai. Xác định sai số số học được chấp nhận và hành vi lỗi mong đợi. Tự xác định expected result từ contract hoặc phép tính độc lập, không lấy output hiện tại hay một câu trả lời khác của AI làm oracle. Gắn mỗi test với quy tắc/bất biến liên quan. Phụ thuộc: T2612-20, T2612-21. Liên kết: PU-03, P28-02/04, PA-07.

  **Đầu ra:** `learning/experiments/linear-model/test-plan.md`. **Hoàn thành khi:** từng ca kiểm thử gắn với rủi ro cụ thể và có kết quả mong đợi độc lập với code sắp viết, kèm lý do hoặc phép tính cho ít nhất một ca số học và một ca lỗi.

  **Evidence hoàn thành (20/12/2026, trước lịch 22/12) — Learning Completed:** [Bài tự luận](learning/evidence/2026-12-20-t2612-22.md) — **23,5/24 (97,92%)**, chỉ tính câu trả lời hoàn chỉnh; 8 câu về independent oracle, numeric tolerance, validation, configuration, failure atomicity và risk-based testing. Hai ca bổ sung Numerical Testing (MAE=2, MSE=14/3) và Fault Injection (lỗi giữa compute, giữ state) đã review; không cộng điểm. [Test plan](learning/experiments/linear-model/test-plan.md) gồm TC01–TC08, expected độc lập, risk/contract, assertion, ưu tiên và giới hạn. Chưa thực thi test contract, chưa huấn luyện hoặc mở Test holdout; triển khai tại T2612-24/25. Không thay đổi baseline/retention. Practical Application: Optional / Not Started, không ảnh hưởng DoD. Bước kế tiếp T2612-23.

- [ ] **T2612-23 · 23/12 — Kết nối hai trục và rà soát tuần.**

  Tự giải thích metric và chia tập ảnh hưởng thế nào đến contract, test và cách diễn giải kết quả. Trong cùng ví dụ, chỉ ra kết quả dự đoán phụ thuộc vào phiên bản model/cấu hình và bộ dữ liệu nào; giải thích vì sao không trộn kết quả không cùng cấu hình. Chọn một hiểu nhầm quan trọng để kiểm chứng bằng ví dụ; rà soát ngắn khối lượng và mức trợ giúp. Phụ thuộc: T2612-19 đến T2612-22. Liên kết: PU-04, P28-03/04, PA-08.

  **Đầu ra:** một ghi chú liên kết hai trục và `learning/reviews/2026-12-23.md`. **Hoàn thành khi:** có ví dụ nối nguyên lý với thiết kế, xác định được thông tin phiên bản tối thiểu để so sánh công bằng, một vấn đề ưu tiên và phạm vi thực nghiệm đã chốt cho giai đoạn tiếp theo.

- [ ] **T2612-24 · 24/12 — Triển khai mô hình nhỏ và baseline.**

  Viết bản Python tối thiểu cho mô hình tuyến tính và baseline dự đoán hằng, ưu tiên tự viết trước khi nhờ AI review. Chạy trên train/development theo kế hoạch; chưa mở tập test. Phụ thuộc: T2612-23. Liên kết: PU-02, PA-04, P28-01.

  **Đầu ra:** code trong `learning/experiments/linear-model/` và kết quả development. **Hoàn thành khi:** code chạy được, giải thích được cách tính tham số/dự đoán và so được hai phương án bằng cùng metric.

- [ ] **T2612-25 · 25/12 — Hoàn thiện contract và kiểm thử thực thi.**

  Áp dụng thiết kế `fit`/`predict`, kiểm tra đầu vào và triển khai các ca kiểm thử đã xác định. Sửa lỗi có bằng chứng; cập nhật thiết kế nếu phát hiện giả định không phù hợp. Chạy toàn bộ test contract sau mỗi thay đổi; dùng một ca biến thể lỗi nhỏ để kiểm tra gate thật sự bắt được vi phạm, không nới expected result chỉ để pass. Ghi nguồn/đường dẫn hoặc symbol cho nhận định về code; đối chiếu diff nếu AI gợi ý. Phụ thuộc: T2612-22, T2612-24. Liên kết: PU-03, P28-02/04, PA-07.

  **Đầu ra:** code module và kiểm thử có thể chạy lại. **Hoàn thành khi:** các ca hợp lệ và ca lỗi cho kết quả mong đợi; giải thích được test bắt lỗi gì và vì sao cần nó; có evidence test bắt lỗi đã chọn và chạy hồi quy trở lại pass trên bản đúng.

- [ ] **T2612-26 · 26/12 — Thử một thay đổi và giải thích tác động.**

  Dự đoán tác động khi thay lượng dữ liệu train, rồi chạy thử với metric và development giữ nguyên. Chỉ thay một yếu tố; không điều chỉnh theo test. Phụ thuộc: T2612-24. Liên kết: PU-02, P28-01/03.

  **Đầu ra:** `learning/experiments/linear-model/results.md` gồm dự đoán, cấu hình và kết quả thực tế. **Hoàn thành khi:** phân biệt quan sát với giả thuyết, giải thích sai khác và giới hạn của thực nghiệm nhỏ.

- [ ] **T2612-27 · 27/12 — Review thiết kế và debug độc lập.**

  Tự rà soát một lỗi hoặc giả định trong pipeline, dùng test tái hiện rồi sửa; sau đó mới nhờ AI phản biện. Nếu chưa tìm thấy lỗi thật, dùng một biến thể có lỗi được gắn nhãn bài tập và giữ riêng bản chạy đúng. Sau phần debug độc lập, mô phỏng một vòng sửa có AI hỗ trợ trên bản sao hoặc nhánh thử nghiệm: lưu checkpoint có test pass, chốt giới hạn lượt sửa (ví dụ tối đa 2 lần) và thời gian trong buổi học, chạy gate sau mỗi lần; dừng sớm nếu lỗi lặp lại, vượt phạm vi hoặc hết ngân sách. Thử tình huống gate thất bại, chỉ hoàn nguyên thay đổi của thực nghiệm, chạy lại test trên bản tốt, đối chiếu phiên bản code/cấu hình được phục hồi với checkpoint (không coi rollback code tự hoàn nguyên dữ liệu hoặc side effect) và ghi vấn đề cần review; không dùng agent tự trị hay rollback phá hủy thay đổi khác. Phụ thuộc: T2612-25. Liên kết: PU-03, P28-02/04, PA-07/08.

  **Đầu ra:** `learning/experiments/linear-model/error-analysis.md` và test tái hiện. **Hoàn thành khi:** chỉ ra nguyên nhân, sửa được lỗi và kiểm chứng lại; evidence tách rõ phần tự làm với trợ giúp; ghi số lượt/thời gian, lỗi, quyết định dừng và kết quả kiểm tra bản khôi phục kèm định danh phiên bản. Đây là mô phỏng kiểm soát thay đổi, không phải benchmark agent.

- [ ] **T2612-28 · 28/12 — Chạy kiểm tra cuối và đóng gói thực nghiệm.**

  Chốt cấu hình trước khi mở test, chạy mô hình và baseline trên cùng tập test; ghi cả kết quả không tốt. Hoàn thiện README về cách chạy, dữ liệu, cấu hình, metric và giới hạn; thử chạy lại từ hướng dẫn. Trong README hoặc manifest nhỏ, lưu release ID, commit/checkpoint tốt, model/tham số hoặc đường dẫn artifact (nếu có), schema đầu vào/đầu ra, phiên bản runtime/phụ thuộc, seed và định danh snapshot/split dữ liệu, cấu hình đã chốt, metric, bộ đánh giá và lệnh chạy test; kiểm tra bản đó phục hồi và truy được kết quả theo release ID, không có secret/dữ liệu nhạy cảm. Phụ thuộc: T2612-25, T2612-26, T2612-27. Liên kết: PA-01/04/07/08, P28-01/02.

  **Đầu ra:** `learning/experiments/linear-model/README.md` và báo cáo kết quả. **Hoàn thành khi:** manifest xác định được phiên bản và tái tạo được kết quả theo sai số cho phép, chạy được test hồi quy, giải thích được sai số và test không bị dùng để chọn cấu hình; nếu tiếp tục chỉnh sửa, ghi nhận cần bộ đánh giá mới.

- [ ] **T2612-29 · 29/12 — Kiểm tra sớm khả năng vận dụng kiến thức AI.**

  Tự giải một bài mới về loss, chia tập hoặc leakage; giải thích vì sao một kết quả tốt chưa đủ chứng minh mô hình tốt. Đối chiếu sau khi lưu bài gốc. Đây là bài vận dụng sớm, chưa phải retention sau 2–4 tuần. Phụ thuộc: T2612-28. Liên kết: P28-01/03/04.

  **Đầu ra:** `learning/evidence/2026-12-29-ai-transfer.md`. **Hoàn thành khi:** có bài làm độc lập, phần đối chiếu và nhận xét tiến bộ/điểm còn yếu so với baseline cùng giới hạn so sánh.

- [ ] **T2612-30 · 30/12 — Kiểm tra sớm khả năng thiết kế và debug.**

  Tự xử lý một yêu cầu mới về validation hoặc đường lỗi dưới dạng chuyển đổi contract/model v1 sang v2 (ví dụ v2 đổi schema hoặc quy tắc dự đoán). Tự nêu phương án và thêm test trước khi nhận trợ giúp: phiên/lần chạy đang dùng v1 không được âm thầm trộn v2; phiên mới chỉ dùng v2 nếu tương thích, nếu không thì từ chối hoặc giữ v1 an toàn. So với phương án đơn giản là đổi phiên bản giữa các lần chạy độc lập; giải thích khi nào pin theo workflow có ích. Mô phỏng cục bộ bằng module/test nhỏ, không dùng tập test holdout để chọn v2; không xây router/agent hoặc deploy. Lưu bản thay đổi và lý do lựa chọn. Phụ thuộc: T2612-28. Liên kết: P28-02/03/04, PA-08.

  **Đầu ra:** `learning/evidence/2026-12-30-software-transfer.md` và thay đổi code/test liên quan. **Hoàn thành khi:** giải thích được tác động tới contract, ít nhất một test phát hiện trộn phiên bản không tương thích và test xác minh phiên bản an toàn/đường lỗi, tất cả test liên quan chạy được và evidence phản ánh đúng mức trợ giúp; chưa coi đây là kiểm tra retention.

- [ ] **T2612-31 · 31/12 — Tổng kết tháng và lập kế hoạch tháng 1.**

  Đối chiếu đầu ra hai trục, mức trợ giúp, chi phí và phần quản trị. Chọn điểm ưu tiên cho PR27-01, lập task đầu tháng 1 và chốt lịch kiểm tra retention theo lần học liên quan cuối cùng. Rà soát PA-07: chọn một quyết định thiết kế có reference code/commit hoặc kết quả test, một giả định/nhận định còn `unknown` (nếu có) và bài học từ vòng sửa/hoàn nguyên; đối chiếu khả năng tự kiểm chứng với mức trợ giúp, thời gian thực tế. Gộp rà soát PA-08 vào cùng evidence: kiểm tra manifest T2612-28 và kết quả T2612-30, tự nêu rủi ro khi đổi giữa phiên, điều kiện chọn giải pháp đơn giản hoặc pin và một điểm củng cố ở PR27-03; không mở rộng agent nếu chưa đủ nền tảng. Phụ thuộc: T2612-29, T2612-30. Liên kết: PA-03/05/07/08, PR27-01.

  **Đầu ra:** `learning/reviews/2026-12.md`, chỉ mục đã cập nhật và phần kế hoạch tháng 1 trong TODO. **Hoàn thành khi:** mọi nhận xét quan trọng có evidence, việc chưa xong có ngày mới, nội dung tháng 1 được ưu tiên và có lịch ôn trễ; có nhận xét dựa trên evidence về quyết định, test, lỗi và khả năng tái lập/chuyển phiên, không mặc định AI giúp tăng năng lực.

### Học bổ sung 16–18/12

- [x] **Coursera — Supervised Machine Learning: Regression and Classification (Andrew Ng)**: người học báo cáo hoàn thành, 9,31 giờ. [Evidence và nhận xét](learning/evidence/2026-12-18-andrew-ng.md). Không thay thế bài độc lập hoặc đầu ra của T2612-19–28.
- [ ] Kiểm tra lại bằng câu hỏi mới, không gợi ý; ghi riêng kết quả sau học (chưa nâng điểm baseline).
- Ưu tiên củng cố metric, chia tập, xử lý dữ liệu thiếu, model versioning và khả năng tái lập trong các task kế tiếp.

## 4. Tiêu chí kết thúc tháng

- [ ] Có baseline sơ bộ cho cả hai trục, lưu riêng bài gốc và phần sửa sau trợ giúp.
- [ ] Có ghi chú AI và thiết kế phần mềm kèm nguồn, ví dụ và câu hỏi còn mở.
- [ ] Có một thực nghiệm chạy lại được, so baseline, có test, kết quả và phân tích giới hạn; lưu checkpoint và manifest phiên bản, xác minh ít nhất một ca lỗi bằng test và kiểm chứng hoàn nguyên theo PA-07/08.
- [ ] Có bài vận dụng độc lập mỗi trục; với trục phần mềm, có mô phỏng chuyển phiên bản an toàn theo T2612-30; không gộp kết quả có trợ giúp với kết quả độc lập.
- [ ] Có review tháng, ưu tiên PR27-01 và lịch retention sau 2–4 tuần.

Nếu chưa đạt, thu nhỏ hoặc chuyển tiếp phần còn thiếu với lý do cụ thể; không đánh dấu hoàn thành dựa trên việc đã dành thời gian.

## 5. Chuyển tiếp sang tháng 1/2027

| Nội dung | Mốc dự kiến | Cách kiểm chứng |
| --- | --- | --- |
| Hoàn thiện baseline và tiêu chí tiến bộ của PR27-01 | Tuần đầu tháng 1; chốt chi tiết trong T2612-31 | Dùng evidence tháng 12, bổ sung bài tương đương còn thiếu và chốt ngưỡng trước chu kỳ mới |
| Retention trục AI | 14/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Bài tương đương không AI, cách lần học cuối 14–28 ngày; ghi lại các lần ôn xen kẽ |
| Retention trục phần mềm | 15/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Tự giải thích thiết kế và debug trên bài mới, cùng nguyên tắc 14–28 ngày |

Mốc retention là đề xuất. Nếu nội dung được học hoặc ôn lại làm thay đổi khoảng trễ, cập nhật lịch và ghi rõ điều kiện đo. Kết quả ôn trong tháng 12 không thay thế các bài kiểm tra này.

## 6. Hướng bổ sung vào lộ trình 2027 (PA-07/08)

Đây là các nội dung đề xuất lồng vào ID hiện có của chiến lược 1.2.0, không phải task mới đã cam kết. Chốt task chi tiết theo evidence của PR27-01 và khối lượng từng quý; người học là owner, ưu tiên tài nguyên sẵn có.

| Thời gian / ID | Năng lực ưu tiên | Đầu ra và điều kiện kiểm chứng |
| --- | --- | --- |
| Q1 · PR27-03 | Verification foundations + release manifest và compatibility contract | Module nhỏ, rule/test độc lập bắt được vi phạm; manifest truy được kết quả và test chuyển phiên bản không tương thích; tự giải thích và debug lỗi mới. |
| Q2 · PR27-05 | AI-assisted development evaluation + shadow inference offline | Bài tương đương tự làm và có AI hỗ trợ; cùng gate, ghi lỗi, review, rework, chi phí và năng lực độc lập. So release tốt và ứng viên trên cùng bộ đánh giá độc lập; shadow không ghi state/gọi hành động có hậu quả, lưu sai khác và quyết định giữ/đổi theo gate. |
| Q3 · PR27-06 | Version pinning, knowledge/index và memory schema compatibility | Mô phỏng phiên nhiều bước/resume có thay đổi index hoặc state; phát hiện trộn phiên bản, kiểm tra quyền hiện hành, dừng an toàn khi không tương thích. So với đổi giữa các phiên; chỉ pin nếu có nhu cầu. |
| Cuối Q3 · PR27-06 (tùy chọn) | Bounded coding-agent experiment hoặc mô phỏng điều phối | Chỉ sau gate PR27-03/05 và nếu không ảnh hưởng retrieval/context: workflow đối chứng, giới hạn phạm vi/lượt/thời gian, dừng lỗi lặp, gate và rollback; không mở rộng nếu không đủ evidence/lợi ích. |
| Q4 · PR27-07 và PR27-08 | Trustworthy + evolvable AI architecture portfolio | Báo cáo quyết định, code/test, kiểm chứng quyền/fallback/hồi quy nếu có, bài độc lập, lỗi và giới hạn. Mô phỏng rollout theo cohort nhỏ, dừng khi gate thất bại, phiên đang chạy xử lý an toàn và rollback/checkpoint có evidence; so chi phí với baseline đơn giản. Giữ nhánh agent tùy chọn, không cần production. |

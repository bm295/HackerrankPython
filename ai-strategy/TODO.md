# Roadmap và danh sách công việc AI

**Cập nhật 21/12/2026 · Kế hoạch từ 16/12/2026**

Cơ sở: [Chiến lược AI đến 2028 — phiên bản 1.2.0](AI_ARCHITECTURE_STRATEGY_2028.md). Các task dưới đây là kế hoạch; trạng thái hoàn thành được cập nhật khi có evidence. Chỉ đánh dấu hoàn thành khi có đầu ra và evidence tương ứng.

## 1. Roadmap tháng 12/2026

Mục tiêu tháng: vận hành một chu kỳ học có AI hỗ trợ, từ baseline đến thực nghiệm và đánh giá độc lập, để chuẩn bị cho PR27-01. Hai trục khởi động:

- **Bản chất AI:** mô hình học từ dữ liệu, loss, chia tập và khả năng khái quát hóa.
- **Kỹ thuật phần mềm:** contract đầu vào/đầu ra, kiểm thử, xử lý lỗi và khả năng chạy lại thực nghiệm.

| Giai đoạn | Thời gian | Task | Kết quả cần có | Liên kết chiến lược |
| --- | --- | --- | --- | --- |
| Khởi động và baseline | 16–18/12 | T2612-16 đến T2612-18 | Kho tối thiểu, bài làm độc lập và rubric sơ bộ cho hai trục | PA-02/05; chuẩn bị PR27-01 |
| Học nền tảng gắn với thiết kế | 19–23/12 | T2612-19 đến T2612-23 | Ghi chú có nguồn, câu hỏi còn mở, thiết kế thực nghiệm và kiểm thử | PU-01/02/04; P28-01/02 |
| Thực nghiệm tích hợp | 24–28/12 | T2612-24 đến T2612-28 | Pilot West Bát Giới local có baseline, contract, test và phân tích lỗi | PA-01/04; P28-01/02/04 |
| Kiểm tra và chuyển tiếp | 29–31/12 | T2612-29 đến T2612-31 | Bài vận dụng mới, review tháng, lịch retention và kế hoạch tháng 1 | P28-03/04; PR27-01 |

Theo quyết định 21/12, mọi code mới đặt trong childhoodgame. Từ 24/12, thực nghiệm coding chuyển sang West bot Bát Giới trong childhoodgame theo [kế hoạch AI local](BAJIE_LOCAL_AI_LEARNING.md). Vận dụng kiến thức mô hình tuyến tính, loss, chia tập, contract, test đã học vào dữ liệu gameplay. Tháng 12 tập trung thiết kế/pilot; Q1 xây vòng lặp Ollama tự sinh patch Rust, thử nghiệm và học từ kết quả. Mục tiêu đến full game và trình độ người chơi giỏi được đánh giá theo gate dự án.

## 2. Cách thực thi

- Mỗi ngày có một task chính. Khi quá tải, thu nhỏ đầu ra hoặc dời task và các phụ thuộc; giữ nguyên ID, ghi ngày mới và lý do.
- Phân bổ nội dung hai trục xấp xỉ 50/50 trên cả chu kỳ. Ghi nhận, chấm và rà soát gói gọn trong 10–15% thời gian học; giảm biểu mẫu nếu vượt khung.
- Với bài baseline hoặc bài độc lập, lưu bản tự làm trước khi nhận gợi ý; phần sửa sau AI lưu riêng. Không đưa đáp án đánh giá vào kho kiến thức trước khi làm bài.
- Evidence tối thiểu: ngày thực hiện, task, bài làm/code/kết quả, mức trợ giúp và một nhận xét về điều hiểu hoặc chưa hiểu. Dùng rubric 0–3 trong chiến lược; chưa đặt điểm tiến bộ trước baseline.
- Đường dẫn tài liệu đầu ra bên dưới tính từ `ai-strategy/`; từ 24/12 mọi code, test, dữ liệu thực nghiệm và báo cáo chạy đặt trong `D:/Code/childhoodgame`; các đầu ra là **file dự kiến cần tạo khi thực hiện task**. Không tạo bản trống chỉ để đánh dấu hoàn thành.
- TODO là nơi quản lý task và lịch ôn; `learning/INDEX.md` là bản đồ tri thức. Kết quả tháng 12 là chuẩn bị, chưa đồng nghĩa PR27-01 đã hoàn tất.

### 2.1. Hai luồng thực thi: Independent Learning và AI-assisted Engineering

| Luồng | Mục tiêu | Cách sử dụng AI | Evidence và tiêu chí hoàn thành |
| --- | --- | --- | --- |
| **Independent Learning** | Năng lực và khả năng giải thích/vận dụng độc lập của người học | Theo yêu cầu từng bài: tự làm trước khi nhận trợ giúp, lưu riêng phần có AI; đánh giá độc lập không dùng AI | Bài làm gốc, rubric, kết quả và mức trợ giúp. Trạng thái: **Learning Completed** khi đạt DoD học tập của task. |
| **AI-assisted Engineering (Practical Application — Optional)** | Chuyển kiến thức thành giá trị kỹ thuật trong repo nghiệp vụ thật | AI được phép thiết kế, viết 100% code, refactor, viết test, chạy kiểm thử và tạo PR. Con người review giải pháp, evidence, rủi ro và quyết định merge. | Repo/PR, commit merge, kết quả test/CI và giới hạn còn lại. Trạng thái: **Practical Application Completed** khi thay đổi đã được kiểm chứng trong phạm vi thực hiện và PR đã merge; ghi rõ gate chưa xác minh hoặc ngoại lệ, không suy diễn CI pass từ merge. |

- Checkbox task chính hiện tại chỉ phản ánh Learning Completed (DoD của task gốc). Dự án Bát Giới là bối cảnh coding của các task học từ 24/12; Practical Application là trạng thái riêng, không thay thế bài độc lập, không tự đóng task học tập; với task chưa có evidence repo thật, ghi nhận **chưa có evidence vận dụng** (hoặc **không áp dụng** nếu là task quản trị/học thuần túy). Practical Application trên repo thật là hoàn toàn tùy chọn cho mọi task, chỉ thực hiện khi người học chủ động lựa chọn và có thời gian hoặc hạn mức token AI dư dả. Không phải điều kiện hoàn thành Learning, không phải phụ thuộc của task tiếp theo, không tạo backlog bắt buộc và không trừ điểm nếu bỏ qua hoặc hoãn. Mặc định ưu tiên Independent Learning; chỉ triển khai repo thật khi người học yêu cầu. Từ quyết định ngày 21/12, childhoodgame là repo duy nhất cho mọi coding thực hành, kể cả bài học độc lập. Codex hỗ trợ xây công cụ khi được yêu cầu; vòng thu dữ liệu, train, sinh patch và thử gameplay của Bát Giới chỉ dùng local runner và Ollama. Evidence thực hành liên kết commit/run trong childhoodgame.
- Khi áp dụng repo thật, xác định phạm vi, kiểm thử và quality gate phù hợp; lưu nguồn evidence kiểm chứng được, không bỏ qua rủi ro chỉ vì AI tạo code. Nếu chưa kiểm chứng toàn bộ gate, ghi rõ phần chưa đạt/chưa chạy và việc còn mở kể cả khi người học đã quyết định merge.
- Không cộng điểm năng lực độc lập, baseline, tiến bộ hoặc retention từ code/test/PR do AI tạo hay kết quả CI. Điểm học tập và lịch đánh giá hiện có giữ nguyên; ghi mức trợ giúp của hai luồng riêng. AI-assisted Engineering không thay đổi các giới hạn bài độc lập, thực nghiệm PA-07 hoặc giới hạn pilot tháng 12.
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

  **Evidence hoàn thành (20/12/2026, trước lịch 22/12) — Learning Completed:** [Bài tự luận](learning/evidence/2026-12-20-t2612-22.md) — **23,5/24 (97,92%)**, chỉ tính câu trả lời hoàn chỉnh; 8 câu về independent oracle, numeric tolerance, validation, configuration, failure atomicity và risk-based testing. Hai ca bổ sung Numerical Testing (MAE=2, MSE=14/3) và Fault Injection (lỗi giữa compute, giữ state) đã review; không cộng điểm. [Test plan](learning/experiments/linear-model/test-plan.md) gồm TC01–TC08, expected độc lập, risk/contract, assertion, ưu tiên và giới hạn. Chưa thực thi test contract, chưa huấn luyện hoặc mở Test holdout; triển khai tại T2612-24/25. Không thay đổi baseline/retention. Practical Application: các contract/rủi ro tương ứng được vận dụng trong test Bát Giới tại T2612-25/26 (37/37 test tổng hợp PASS ngày 23/12); xem [evidence T2612-26](learning/evidence/2026-12-23-t2612-26.md). Không có PR riêng cho T2612-22. Bước kế tiếp T2612-23.

- [x] **T2612-23 · 23/12 — Kết nối hai trục và rà soát tuần.**

  Tự giải thích metric và chia tập ảnh hưởng thế nào đến contract và test. Chọn một hiểu nhầm để kiểm chứng; rà soát ngắn khối lượng.

  **Đầu ra:** `learning/reviews/2026-12-23.md`. **Hoàn thành khi:** có một ví dụ nối hai trục và phạm vi thực nghiệm đã chốt.

  Phụ thuộc: T2612-19 đến T2612-22. Liên kết: PU-04, P28-03/04, PA-08.

  **Evidence hoàn thành (21/12/2026, trước lịch 23/12) — Learning Completed:** [Rà soát tuần T2612-23](learning/reviews/2026-12-23.md) — bài ôn **5/5 (100%)**, độ khó 3/10, có lập luận cho từng câu về fit/predict, classification/regression, MAE/MSE, failure atomicity và model/config. Review tổng hợp ví dụ nối metric, split và contract/test từ evidence T2612-21/22; hiệu chỉnh hiểu nhầm regression phải dự đoán tương lai. Giữ phạm vi LR/CB, 300 mẫu, split 210/45/45, MSE, Test holdout đến T2612-28. Chưa thực thi training/test contract; không thay đổi baseline/retention. Practical Application: Optional / Not Started. Bước kế tiếp T2612-24.

- [x] **T2612-24 · 24/12 — Baseline và mô hình hồi quy gameplay Bát Giới.**

  Encounter đã chọn (21/12/2026): boss hồ lô ở cửa hang Stage 1 (enemy 18581), checkpoint `west_dos_bot/checkpoints/stage1_bajie_before_cave_food_preserved_hp_20261209` (HP ban đầu 100, reload verified theo metadata). Runner `--gourd-boss`, telemetry `gourd_telemetry.jsonl`, batch/evolutionary search local đã có. Thu hoặc tái sử dụng episode có nguồn rõ; chia train/development/test theo episode, xác định target HP loss (hoặc metric số phù hợp), fit hồi quy tuyến tính và baseline hằng bằng dữ liệu train. Đo MSE development, ghi giới hạn sample. Tự giải thích tham số, dự đoán và leakage trước AI review. Phụ thuộc: T2612-23. Liên kết: PU-02, PA-04, P28-01.

  **Đầu ra:** code/data và kết quả trong childhoodgame (`game_bot_agent/`, `analysis/`); liên kết evidence về ai-strategy. **Hoàn thành khi:** baseline gameplay lặp lại được, so sánh được LR và baseline hằng trên development, test tách riêng.

  **Evidence tiến độ (21/12/2026, trước lịch 24/12) — Knowledge Completed / Coding In Progress:** [Bài tự luận T2612-24](learning/evidence/2026-12-21-t2612-24.md) — 5 câu, độ khó 4/10, **14,25/15 (95%) lần đầu theo từng ý**, **14,75/15 (98,33%) sau phản hồi AI**. Có bài trả lời gốc và phần bổ sung câu 5b tách riêng; AI phản hồi xen kẽ nên không coi là phép đo độc lập toàn bài. Cần phân biệt generalization gap với kết luận overfitting, residual lớn với outlier. Chưa có evidence fit LR/CB hoặc MSE Development trên bài cũ. Từ 24/12 coding chuyển sang dữ liệu gameplay Bát Giới; giữ holdout độc lập cho pilot mới, chưa đạt DoD task chính, giữ checkbox mở; không thay đổi baseline/retention. Practical Application: Optional / Not Started.

  **Hoàn thành (22/12/2026, trước lịch 24/12) — Learning Completed:**

  - [x] Chọn boss Hồ Lô (enemy 18581), checkpoint và telemetry.
  - [x] Thu đủ 20 episode (14 Train, 3 Development, 3 Test) bằng collector và Ollama local; xử lý lỗi trùng policy, timeout và resume thành công.
  - [x] Kiểm tra dữ liệu: integrity pass, rank ma trận Train 6/6; Ollama đánh giá pilot_ready. Test chỉ kiểm tra tính toàn vẹn.
  - [x] Fit Linear Regression và Constant Baseline trên Train, đánh giá Development. MSE Train: LR 2.818,21 / CB 5.344,24; MSE Development: LR 11.786,55 / CB 7.719,56. Chọn Constant Baseline (298,57 HP loss dự đoán). Test chưa đánh giá.
  - [x] Trả lời ba câu phân tích kết quả: **8,5/9 (94,44%)**; phân biệt đúng dấu hiệu overfitting và kết luận, chọn CB theo MSE Development. Chi tiết bài gốc, cách chấm và giới hạn tại [evidence T2612-24](learning/evidence/2026-12-21-t2612-24.md). Ollama review hoàn thành nhưng diễn giải kém, người học đã giải thích kết quả qua bài trả lời gửi trong chat.

  Code: `childhoodgame/game_bot_agent/collect_bajie_ollama.py`, `validate_bajie_dataset.py`, `train_bajie_regression.py`. Run: `childhoodgame/analysis/bajie-ollama-collection-20261221-221530-904657/` (`validation_report.json`, `regression_report.json`). Unit test collector/Ollama 8/8, hồi quy 3/3 theo các lượt kiểm tra. Code AI hỗ trợ, người học chạy local; mức trợ giúp khi soạn bài phân tích chưa được xác nhận. Đạt DoD học tập, giữ Test đến T2612-28. Practical Application: Completed (tích hợp trực tiếp trên origin/master ([4e98218](https://github.com/bm295/childhoodgame/commit/4e98218216e5a867749d17b4ae6ac19b339e6102), kiểm tra 23/12)); không có PR hồi quy/A/B đang mở, không có PR merge riêng. Đã hoàn thành phần tích hợp, chưa xác minh CI. Tiếp theo T2612-25.

- [x] **T2612-25 · 25/12 — Contract và kiểm thử runner local.**

  **Điều chỉnh sau review T2612-24 (22/12):** giữ mục tiêu contract/testing. Đã chạy lại 15/15 test collector, Ollama, hồi quy và tổng hợp telemetry thành công; LR có MSE Development cao hơn CB khoảng 52,7%, chỉ có 3 episode Development và cả 17 episode Train/Development đều chưa thắng boss. Cần kiểm chứng phép đo và runner trước khi thử A/B ngày 26/12. CB là mô hình dự đoán được chọn sơ bộ; chưa có evidence cải thiện gameplay.

  - **P0 — Contract dữ liệu và kết quả:** dùng fixture tự tạo để kiểm tra `observed_hp_loss` = tổng các lần HP giảm giữa hai mẫu, kể cả khi hồi HP hoặc hồi sinh xen kẽ; phân biệt với HP đầu trừ HP cuối. Kiểm tra timeout/chưa thắng, deaths, captures và boss progress; HP loss thấp hoặc scene entry chưa đủ xác nhận thắng. Kiểm tra checkpoint, hash binary/source/trace, CSV và `complete.json` bất nhất, episode trùng, telemetry sai thứ tự.
  - **P0 — Kiểm thử lỗi:** tái sử dụng test hiện có; bổ sung ít nhất một ca kiểm tra validator phát hiện dữ liệu sai hoặc runner xử lý lỗi publish/resume bằng fixture cô lập. Chứng minh biến thể lỗi bị bắt, bản đúng pass, và state hợp lệ được bảo toàn nếu thao tác thất bại.
  - **P1 — Fit/predict và leakage:** đối chiếu oracle tính tay cho mean baseline, prediction và MSE; kiểm tra input không hợp lệ/rank thiếu, fit chỉ trên Train. Development dùng chọn mô hình; giữ Test đến T2612-28. Chưa cần train thêm mô hình trong phiên này.
  - **Independent Learning:** tự viết expected và lý do ưu tiên test trước phản hồi AI; giải thích vì sao integrity pass hoặc JSON đúng schema chưa bảo đảm metric hay lập luận đúng. Đối chiếu một nhận định Ollama với số liệu Python ngày 24/12.

  Phụ thuộc: T2612-22, T2612-24. Liên kết: PU-03, PA-07, P28-02/04.

  **Đầu ra/DoD:** bảng contract/expected/actual, ca lỗi bị bắt và bản đúng pass, bài giải thích độc lập ngắn. Nếu chọn thực hành, lưu code/test và log trong childhoodgame; ghi rõ giới hạn còn lại trước A/B. Practical Application tùy chọn theo quy tắc Independent Learning. Giữ 3 Test holdout đến T2612-28.

  **Hoàn thành (22/12/2026, trước lịch 25/12) — Learning Completed:** 8 bài luyện **77,5/80 (96,875%)**, AI phản hồi xen kẽ; mức trợ giúp khi soạn bài chưa xác nhận. Đã giải thích contract HP loss/timeout, integrity, baseline/MSE, rank và leakage. 15/15 unit test, 4/4 fixture HP loss PASS; fixture trace lỗi bị từ chối và state kiểm tra được bảo toàn; oracle baseline và input lỗi đạt expected. [Evidence T2612-25](learning/evidence/2026-12-22-t2612-25.md) ghi phạm vi đã chạy/đọc và giới hạn. Bài Ollama là tình huống giả định, đối chiếu report thật do AI hỗ trợ. Giữ Test đến T2612-28. Practical Application: phần thực hành tùy chọn chuyển sang T2612-26 theo quyết định 22/12. Tiếp theo T2612-26.

- [x] **T2612-26 · 26/12 — Thử chiến thuật và đo tác động.**

  Chọn một biến policy (khoảng cách, thời điểm né hoặc cách phản công) từ code và telemetry; dùng evolutionary search hoặc cấu hình local có sẵn để thử A/B trên Development cùng checkpoint. Dự đoán trước khi chạy; giữ cùng binary/source, checkpoint, timeout và điều kiện chạy, ghi số lượt mỗi nhóm và seed nếu có. Không dùng Test để tuning. Phụ thuộc: T2612-24, T2612-25. Liên kết: PU-02, P28-01/03.

  **Điều chỉnh sau T2612-25 (22/12):** giữ mục tiêu A/B, ưu tiên bằng chứng kết quả gameplay.

  - **P0 — Trước A/B:** xác nhận checkpoint và hash đầu vào, trace/CSV/summary nhất quán, episode không trùng; phân biệt timeout hợp lệ với lỗi runner. Rà soát kết quả theo contract T2612-25.
  - **P0 — Đo tác động:** tỷ lệ thắng dựa trên proof.boss_defeated, boss HP còn lại/tiến triển boss, deaths, captures, observed_hp_loss và elapsed. Nếu cả hai nhóm đều timeout, so tiến triển boss và metric phụ; HP loss thấp hoặc scene entry chưa đủ xác nhận thắng. Ghi số lượt và kết quả từng episode, so cùng điều kiện.
  - **P1 — Phân tích:** ghi trước giả thuyết từ telemetry Development, đối chiếu quan sát và ghi giới hạn mẫu nhỏ/một checkpoint. CB vẫn là predictor HP loss chọn sơ bộ, chưa có evidence cải thiện gameplay. Giữ 3 Test holdout đến T2612-28; chưa cần train thêm mô hình.

  **Practical Application tùy chọn chuyển từ 25/12 (22/12):**

  - [x] AI bổ sung `childhoodgame/game_bot_agent/test_bajie_contracts.py` để chạy offline, kiểm thử hồi sinh/HP loss, trace sai, CSV lệch metadata, trace trùng giữa Train/Development giả lập, input lỗi, publish CSV thất bại và resume episode sau lỗi publish. 7/7 test mới PASS, chỉ dùng fixture tạm; ca rank thiếu và giữ Test có test hồi quy sẵn.
  - [x] AI cung cấp `childhoodgame/game_bot_agent/compare_bajie_policies.py` để kiểm tra snapshot, tạo kế hoạch A/B một tham số, chạy AB/BA cùng checkpoint và timeout, ghi CSV và `comparison.json`, resume theo cấu hình đã lưu. Preflight snapshot T2612-24 PASS; A/B giả lập và resume PASS; đã chạy gameplay thật 23/12 (4 episode).
  - [x] Đã chạy test hồi quy/collector, chọn BAJIE_SUCTION 19 → 20, ghi giả thuyết; chạy A/B local với `--run`, review báo cáo và giới hạn; giữ Test đến T2612-28. Không cần Ollama cho hai script này. Ví dụ `BAJIE_SUCTION` 19 → 20 là cấu hình minh họa, cần chốt giả thuyết trước khi chạy. Với 2 cặp, 4 episode × timeout 120 giây; cần DOSBox có focus, cộng thời gian khởi động. Không có seed gameplay do runner chưa hỗ trợ.

  - [x] Bổ sung 4 test checkpoint state/metadata, binary/source hash sai, 8 test runner timeout/thiếu hoặc mâu thuẫn boss proof; sửa điều kiện kết thúc runner. 19/19 test contract và 37/37 test tổng hợp PASS ngày 23/12. Dùng fixture tạm, chưa commit/push thay đổi mới.

  Lệnh PowerShell từ `D:/Code/childhoodgame`:

  ```powershell
  .\.venv\Scripts\python.exe .\game_bot_agent\test_bajie_contracts.py
  .\.venv\Scripts\python.exe .\game_bot_agent\compare_bajie_policies.py --collection "analysis/bajie-ollama-collection-20261221-221530-904657" --parameter BAJIE_SUCTION --value 20 --pairs 2 --hypothesis "Tang khoang cach tranh hut, ky vong giam HP loss va giu boss progress"
  ```

  Lệnh thứ hai mặc định chỉ kiểm tra và in kế hoạch. Sau khi chốt giả thuyết, thêm `--run` để chơi thật; resume bằng `--resume "analysis/bajie-ab-<timestamp>" --run`.

  **Đầu ra:** thiết kế A/B, metric/expected và kết luận có căn cứ; nếu chọn thực hành, lưu cấu hình và kết quả trong childhoodgame. Phân biệt giả thuyết và quan sát thực; ghi phần chưa chạy nếu chỉ hoàn thành học tập. Practical Application tùy chọn.

  **Hoàn thành (23/12/2026, trước lịch 26/12) — Learning Completed:** A/B 2 cặp AB/BA, cùng snapshot và timeout 120s; cả 4 episode timeout; A → B: HP boss 192,5 → 177,5 (−7,8%), HP loss 462 → 289 (−37,4%), deaths 4,5 → 2,5 (−44,4%), captures 0,5 → 2 (+300%, bất lợi), win rate 0% cả hai. Người học phân tích 3 câu **9/10**, chọn B=20 làm ứng viên, đã ghi phản hồi về captures và cỡ mẫu. Kiểm tra lại snapshot/trace/CSV/complete.json/HP loss/timeout PASS. [Evidence T2612-26](learning/evidence/2026-12-23-t2612-26.md). Practical Application: script A/B và hồi quy đã tích hợp trực tiếp master 4e98218; run thực tế hoàn thành; test/sửa runner bổ sung đã kiểm chứng local (37/37), chưa commit/push/CI. T2612-25 chuyển thực hành sang đây đã hoàn thành phần kiểm thử. Giữ 3 Test đến T2612-28. Tiếp theo T2612-27.

- [x] **T2612-27 · 27/12 — Ollama đọc code và đề xuất Rust diff.**

  Kiểm tra Ollama local, snapshot source Bát Giới và phần Ngộ Không liên quan, cung cấp telemetry development. Thử yêu cầu JSON có evidence ID, file/symbol, Rust diff và cách kiểm chứng, hoặc insufficient_evidence; tự review một lỗi/giới hạn bằng code. Chưa cần tự động apply/train ở pilot này. Phụ thuộc: T2612-25, T2612-26. Liên kết: PA-07/08, P28-02/04.

  **Đầu ra:** response Ollama, diff ứng viên nếu có và review có căn cứ. Hoàn thành khi xác minh schema, source và evidence; ghi rõ trường hợp chưa tạo patch hợp lệ. Vòng sửa tự động tiếp tục Q1.

  **24/12/2026 — T2612-27 đã được chấp nhận với hỗ trợ của AI.** Người học chạy Ollama local (llama3.2:3b) trên snapshot Bát Giới, phần Ngộ Không liên quan và 3 lượt development. Codex kiểm tra JSON, đối chiếu mã nguồn và bằng chứng, viết cả hai bản review theo yêu cầu. Ba ID hợp lệ nhưng Ollama ghi sai BAJIE_SUCTION ở 2 lượt, thiếu đường dẫn đầy đủ và trả về proposal với rust_diff = null. Chưa có patch hợp lệ. T2612-28 đánh giá baseline. Learning Completed ngày 24/12/2026. Sau khi Codex gợi ý câu hỏi, đoạn mã và ví dụ up, người học gửi bài review nhận định thứ nhất trong verification, chỉ ra thiếu đầu vào và hành động mong đợi, đối chiếu hai nhánh up/down ở dòng 117–127. [Bài người học gửi](../../childhoodgame/analysis/T2612-27-20261224-223528/review-independent.md) [Phản hồi Ollama](../../childhoodgame/analysis/T2612-27-20261224-223528/ollama-response.json) · [Review](../../childhoodgame/analysis/T2612-27-20261224-223528/review.md) · [Đối chiếu hai nhánh](../../childhoodgame/analysis/T2612-27-20261224-223528/review-self.md)

- [x] **T2612-28 · 28/12 — Đánh giá pilot và tái lập.**

  Đóng băng cấu hình LR/baseline và ứng viên gameplay trước khi mở holdout, chạy đánh giá một lần cùng điều kiện; ghi MSE, kết quả qua encounter, HP/time, lỗi và giới hạn. Lưu README/lệnh chạy, phiên bản, checkpoint, seed và kết quả trong childhoodgame. Nếu patch chưa hợp lệ, đánh giá baseline và ghi blocker rõ. Phụ thuộc: T2612-25/26/27. Liên kết: PA-01/04/07/08, P28-01/02.

  **Hoàn thành khi:** pilot chạy lại được, có số đo holdout và quyết định kế tiếp dựa trên evidence.

  **Hoàn thành (24/12/2026, trước lịch 28/12) — Learning Completed.** Người học chốt cấu hình LR, CB và A/B, lưu SHA-256 rồi chạy đánh giá một lần trên 3 lượt test. Codex viết script, đối chiếu kết quả development và tổng hợp README. MSE dự đoán HP mất trên test là 115.850,56 với LR và 18.258,80 với CB. Giữ CB làm baseline theo lựa chọn trên development. Cả 3 lượt hết giờ sau khoảng 120 giây, không thắng boss. Không lượt nào khớp đầy đủ A hoặc B nên chưa xác nhận được hiệu quả của BAJIE_SUCTION=20. T2612-27 chưa có patch Rust hợp lệ. Nếu kiểm chứng A/B tiếp, dùng lượt gameplay mới cùng checkpoint và thời hạn. Tiếp theo T2612-29. [README và cách tái lập](../../childhoodgame/analysis/T2612-28-20261224-232900/README.md) · [Kết quả test](../../childhoodgame/analysis/T2612-28-20261224-232900/test-results.json)

- [x] **T2612-29 · 29/12 — Kiểm tra sớm khả năng vận dụng kiến thức AI.**

  Tự giải một bài mới về loss, chia tập hoặc leakage từ episode gameplay; giải thích vì sao một kết quả tốt chưa đủ chứng minh mô hình tốt. Đối chiếu sau khi lưu bài gốc. Đây là bài vận dụng sớm, chưa phải retention sau 2–4 tuần. Phụ thuộc: T2612-28. Liên kết: P28-01/03/04.

  **Đầu ra:** `learning/evidence/2026-12-29-ai-transfer.md`. **Hoàn thành khi:** có bài làm độc lập, phần đối chiếu và nhận xét tiến bộ/điểm còn yếu so với baseline cùng giới hạn so sánh.

  **Hoàn thành (24/12/2026, trước lịch 29/12) — Learning Completed.** Người học giải thích vì sao dùng lại 3 lượt test để chỉnh LR làm sai lệch đánh giá và đề xuất so sánh LR/CB trên cùng tập mới sau khi chốt mô hình. Codex đưa đề, in lại số liệu và đối chiếu sau khi lưu bài gốc. So với baseline AI3, bài này giải thích được cơ chế khiến MSE giảm trên dữ liệu đã xem nhưng sai số trên lượt mới có thể tăng. Cần củng cố cách chọn tập đại diện. Hai tình huống khác nhau, chưa đo retention. [Bài gốc và đối chiếu](learning/evidence/2026-12-29-ai-transfer.md). Tiếp theo T2612-30.

- [x] **T2612-30 · 30/12 — Kiểm tra sớm khả năng thiết kế và debug.**

  Tự xử lý một yêu cầu validation hoặc đường lỗi mới trong runner childhoodgame, nêu phương án và test trước khi nhận trợ giúp.

  **Đầu ra:** `learning/evidence/2026-12-30-software-transfer.md`. **Hoàn thành khi:** giải thích contract, có test ca lỗi và ghi mức trợ giúp. Compatibility/pinning chuyển Q1/Q3 2027.

  Phụ thuộc: T2612-28. Liên kết: P28-02/03/04, PA-08.

  **Hoàn thành (24/12/2026, trước lịch 30/12) — Learning Completed.** Người học tự mô tả KeyError, đề xuất contract ValueError kèm gợi ý tên đúng và viết test kiểm tra thông báo cùng việc chưa đọc dữ liệu. Codex xác nhận từng phần, lưu bài gốc, sửa lỗi cú pháp test, chuyển sang unittest và bổ sung validation trong plan(). Tái hiện lỗi trước sửa, sau sửa 33/33 test local đạt. Kết quả kỹ thuật có AI hỗ trợ. [Bài gốc và kiểm chứng](learning/evidence/2026-12-30-software-transfer.md). Tiếp theo T2612-31.

- [ ] **T2612-31 · 31/12 — Tổng kết tháng và lập kế hoạch tháng 1.**

  **Tiến độ 24/12/2026.** Đã hoàn thành sớm bài AI ngày 25/12 và phần tự đánh giá AI3, SW3 của phiên 1. [Review tháng](learning/reviews/2026-12.md) ghi kết quả, điểm cần củng cố và đề xuất kiểm chứng PR27-01. Còn các buổi 26–30/12, cập nhật lịch ôn theo ngày học thực tế và phiên 2. Tiếp theo chạy lại development theo README T2612-28.

  **Điều chỉnh ngày 24/12/2026.** T2612-30 đã xong sớm. Dùng 7 ngày còn lại cho T2612-31, ưu tiên boss hồ lô. Từ 25 đến 30/12 dành 45 phút/ngày, ngày 31/12 chia hai phiên 45 phút. Tổng 6 giờ, chia đều AI và kỹ thuật phần mềm. Ghi thời gian thực tế và mức trợ giúp. Lưu bài tự làm trước khi đối chiếu với AI.

  | Ngày | Việc thực hiện | Bằng chứng cần lưu |
  | --- | --- | --- |
  | 25/12 · AI | Hoàn thành sớm 24/12. Chọn tỷ lệ hạ boss trong 120 giây, giải thích vai trò của HP mất và đề xuất 10 cặp A/B. | [Bài gốc, đối chiếu và điểm cần củng cố](learning/evidence/2026-12-25-t2612-31-ai.md) |
  | 26/12 · SE | Từ README T2612-28, chạy lại bước development trong phiên PowerShell mới. Kiểm tra phiên bản, hash, checkpoint và kết quả. Tự giải thích một ca lỗi runner. | Lệnh, kết quả, sai khác nếu có và cách xử lý. Giữ nguyên kết quả test đã chấm. |
  | 27/12 · AI | Dùng telemetry development và 4 lượt A/B ngày 23/12. Liệt kê thời điểm bị bắt, khoảng cách và trạng thái boss ngay trước đó nếu trace có đủ trường. | Bảng theo lượt và ID trace. Ghi trường thiếu, phân biệt quan sát với giả thuyết. |
  | 28/12 · SE | Đối chiếu một lần bị bắt với nhánh quyết định trong Rust. Tự thiết kế ca kiểm thử quanh ngưỡng khoảng cách ngang 125 và hành động 64. | Dòng code, đầu vào, hành động mong đợi, kết quả test hoặc lý do chưa tái hiện được. |
  | 29/12 · AI | Đọc lại sai số LR theo lượt từ báo cáo đã lưu. Giải thích dự đoán HP mất âm và thiết kế đợt A/B mới. Chốt chỉ số, số lượt, cách xử lý timeout và điều kiện dừng trước khi chạy. | Kế hoạch so sánh với CB cho dự đoán và A/B cho gameplay. Ghi rõ dữ liệu nào đã dùng để chọn ứng viên. |
  | 30/12 · SE | Tự làm một ca lỗi mới về dữ liệu hoặc resume. Kiểm tra cách runner từ chối đầu vào sai và giữ lại kết quả hợp lệ. Rà soát thay đổi cục bộ của T2612-30. | Bài gốc, test trước/sau, trạng thái Git và mức trợ giúp. |
  | 31/12 · AI | Phiên 1. Tổng kết bài độc lập, đối chiếu baseline, chọn một lỗ hổng mỗi trục. Chốt câu hỏi kiểm chứng tháng 1 và lịch ôn trễ theo ngày học thực tế. | Bảng kết quả, giới hạn và tiêu chí tiến bộ cho PR27-01. |
  | 31/12 · SE | Phiên 2. Tổng kết evidence, thời gian và mức trợ giúp. Chốt checkpoint, ngân sách Ollama, điều kiện giữ hoặc loại ứng viên, cách hoàn nguyên. Cập nhật chỉ mục. | Review tháng và kế hoạch tháng 1 có người thực hiện, ngày kiểm tra và việc còn thiếu. |

  **Đầu ra:** [review tháng](learning/reviews/2026-12.md) và [chỉ mục](learning/INDEX.md). Hoàn thành khi có nhận xét dựa trên bằng chứng, kế hoạch kiểm chứng boss hồ lô, lịch ôn trễ và ngày mới cho việc còn thiếu. Lưu code và dữ liệu chạy trong childhoodgame. Ghi riêng kết quả có AI hỗ trợ.

  **Mốc thực nghiệm đề xuất để chốt ngày 31/12.** Giữ A với suction 19 làm mốc và B với 20 làm ứng viên. Cả 4 lượt cũ đều hết giờ, số lần bị bắt trung bình tăng từ 0,5 lên 2. Ưu tiên tỷ lệ thắng trong 120 giây, sau đó xét HP boss còn lại, số lần bị bắt, HP mất và số lần chết. Chốt mức chấp nhận cho từng chỉ số trước khi chạy. Nếu chưa đủ bằng chứng, giữ A và ghi rõ điều cần đo tiếp. [Kết quả A/B](learning/evidence/2026-12-23-t2612-26.md) · [Kế hoạch 2027](TODO_2027.md).

  Phụ thuộc: T2612-29, T2612-30. Liên kết: PA-03/05/07/08, PR27-01.

### Học bổ sung 16–18/12

- [x] **Coursera — Supervised Machine Learning: Regression and Classification (Andrew Ng)**: người học báo cáo hoàn thành, 9,31 giờ. [Evidence và nhận xét](learning/evidence/2026-12-18-andrew-ng.md). Không thay thế bài độc lập hoặc đầu ra của T2612-19–28.
- [x] Kiểm tra lại theo lịch 25/12 trong T2612-31 bằng câu hỏi mới, không gợi ý. [Kết quả sau học ngày 24/12](learning/evidence/2026-12-25-t2612-31-ai.md) được ghi riêng, giữ nguyên điểm baseline.
- Ưu tiên củng cố metric, chia tập, xử lý dữ liệu thiếu, model versioning và khả năng tái lập trong các task kế tiếp.

## 4. Tiêu chí kết thúc tháng

- [ ] Có baseline sơ bộ cho cả hai trục, lưu riêng bài gốc và phần sửa sau trợ giúp.
- [ ] Có ghi chú AI và thiết kế phần mềm kèm nguồn, ví dụ và câu hỏi còn mở.
- [ ] Có một thực nghiệm chạy lại được, so baseline, có test, kết quả và phân tích giới hạn; xác minh ít nhất một ca lỗi bằng test và chạy lại từ README.
- [ ] Có bài vận dụng độc lập mỗi trục; không gộp kết quả có trợ giúp với kết quả độc lập.
- [ ] Có review tháng, ưu tiên PR27-01 và lịch retention sau 2–4 tuần.

Nếu chưa đạt, thu nhỏ hoặc chuyển tiếp phần còn thiếu với lý do cụ thể; không đánh dấu hoàn thành dựa trên việc đã dành thời gian.

## 5. Chuyển tiếp sang tháng 1/2027

[Xem TODO đầy đủ từng ngày năm 2027](TODO_2027.md).

| Nội dung | Mốc dự kiến | Cách kiểm chứng |
| --- | --- | --- |
| Hoàn thiện baseline và tiêu chí tiến bộ của PR27-01 | Tuần đầu tháng 1; chốt chi tiết trong T2612-31 | Dùng evidence tháng 12, bổ sung bài tương đương còn thiếu và chốt ngưỡng trước chu kỳ mới |
| Retention trục AI | 14/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Bài tương đương không AI, cách lần học cuối 14–28 ngày; ghi lại các lần ôn xen kẽ |
| Retention trục phần mềm | 15/01/2027, điều chỉnh theo lần học liên quan cuối cùng | Tự giải thích thiết kế và debug trên bài mới, cùng nguyên tắc 14–28 ngày |

Mốc retention là đề xuất. Nếu nội dung được học hoặc ôn lại làm thay đổi khoảng trễ, cập nhật lịch và ghi rõ điều kiện đo. Kết quả ôn trong tháng 12 không thay thế các bài kiểm tra này.

## 6. Hướng bổ sung vào lộ trình 2027 (PA-07/08)

Các mốc kiểm chứng đã được đưa vào ID hiện có trong TODO_2027.md. Chốt phạm vi theo evidence của PR27-01 và khối lượng từng quý. Người học chủ trì và ưu tiên tài nguyên sẵn có.

| Thời gian / ID | Năng lực ưu tiên | Đầu ra và điều kiện kiểm chứng |
| --- | --- | --- |
| Q1 · PR27-03 | Verification foundations + release manifest và compatibility contract | Module nhỏ, rule/test độc lập bắt được vi phạm; manifest truy được kết quả và test chuyển phiên bản không tương thích; tự giải thích và debug lỗi mới. |
| Q2 · PR27-05 | AI-assisted development evaluation + shadow inference offline | Bài tương đương tự làm và có AI hỗ trợ; cùng gate, ghi lỗi, review, rework, chi phí và năng lực độc lập. So release tốt và ứng viên trên cùng bộ đánh giá độc lập; shadow không ghi state/gọi hành động có hậu quả, lưu sai khác và quyết định giữ/đổi theo gate. |
| Q3 · PR27-06 | Version pinning, knowledge/index và memory schema compatibility | Mô phỏng phiên nhiều bước/resume có thay đổi index hoặc state; phát hiện trộn phiên bản, kiểm tra quyền hiện hành, dừng an toàn khi không tương thích. So với đổi giữa các phiên; chỉ pin nếu có nhu cầu. |
| Cuối Q3 · PR27-06 (tùy chọn) | Bounded coding-agent experiment hoặc mô phỏng điều phối | Chỉ sau gate PR27-03/05 và nếu không ảnh hưởng retrieval/context: workflow đối chứng, giới hạn phạm vi/lượt/thời gian, dừng lỗi lặp, gate và rollback; không mở rộng nếu không đủ evidence/lợi ích. |
| Q4 · PR27-07 và PR27-08 | Trustworthy + evolvable AI architecture portfolio | Báo cáo quyết định, code/test, kiểm chứng quyền/fallback/hồi quy nếu có, bài độc lập, lỗi và giới hạn. Mô phỏng rollout theo cohort nhỏ, dừng khi gate thất bại, phiên đang chạy xử lý an toàn và rollback/checkpoint có evidence; so chi phí với baseline đơn giản. Giữ nhánh agent tùy chọn, không cần production. |

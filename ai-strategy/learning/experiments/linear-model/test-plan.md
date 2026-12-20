# T2612-22 — Linear Model Test Plan

- Lịch 22/12/2026, hoàn thành thiết kế 20/12/2026.
- Contract: [design.md](design.md); protocol: [evaluation-plan.md](evaluation-plan.md); [bài làm và chấm điểm](../../evidence/2026-12-20-t2612-22.md).
- Phạm vi: thiết kế trước implementation; **chưa chạy test contract**, chưa chọn thuật toán chính thức, chưa fit LR/CB và không đọc nhãn Test holdout. T2612-24 triển khai, T2612-25 chạy test và kiểm tra biến thể lỗi.
- AI chuẩn hóa bảng test từ bài tự luận và hai ca bổ sung của người học; các chi tiết API, fixture, tolerance và cơ chế đồng bộ đề xuất cần kiểm tra với implementation, không tính điểm độc lập.

## 1. Oracle và contract chung

Nguồn expected độc lập: đặc tả ở design.md, phép tính tay, trạng thái trước action đã biết, và invariant; không dùng output code cần test hay một câu trả lời AI khác làm oracle. Dùng fixture nhỏ riêng biệt với 300 mẫu thực nghiệm; Test holdout chỉ cho T2612-28.

- fit(X,y): validate trước compute; X/y tồn tại, không rỗng, số mẫu bằng nhau, số hữu hạn, không đổi input. Sau thành công trained có đầy đủ tham số hữu hạn; nếu lỗi giữ trạng thái tốt trước đó (Unfit hoặc Trained).
- predict(X): chỉ được gọi khi trained, input số hợp lệ và cùng số feature; trả đúng số dự đoán, không sửa state.
- Đề xuất interface một feature, test dùng array/list 1D; exception type và thông báo chính thức chốt khi triển khai, ví dụ ValueError cho input/config sai, lỗi trạng thái riêng nếu chưa fit; không bắt buộc text message giống từng ký tự, nhưng kiểm tra nội dung có ý nghĩa và đúng exception type theo contract.
- Config learning_rate/epochs chỉ áp dụng nếu chọn thuật toán iterative có các hyperparameter đó; nếu OLS không có chúng, đánh dấu các nhánh tương ứng N/A có lý do, test preconditions cấu hình thật (nếu có), không thêm tham số giả. Với GD, đề xuất rate hữu hạn dương, epochs integer dương (không bool); giới hạn trên nếu contract quy định.
- Với lỗi sau compute, giữ toàn bộ committed state, kể cả version/metadata nếu có; ưu tiên immutable candidate snapshot rồi atomic publish, không update hai tham số công khai riêng rẽ. Nếu không xác minh được state tốt, fail closed theo design.
- Các test concurrency mô phỏng tình huống service retrain/predict đồng thời; nếu module không cam kết thread safety, chốt boundary coordinator/lock và kiểm thử ở đó, không tuyên bố có thread safety khi chưa kiểm chứng.

## 2. Test inventory

| ID | Rủi ro và contract | Setup / Action | Expected độc lập và assertion | Ưu tiên |
| --- | --- | --- | --- | --- |
| TC01 | Core prediction/metric sai; postcondition và invariant | Fixture trained w=2,b=1; X=[1,2,3], actual=[2,7,10]; predict & evaluate. Thêm fit trên dữ liệu đúng đường thẳng X=[1,2,3], y=[3,5,7] nếu thuật toán OLS có intercept | Prediction [3,5,7], MAE=2, MSE=14/3; assert riêng; shape=3; state/input không đổi qua predict. Với OLS, w=2,b=1 và trained; nếu iterative chọn tiêu chí hội tụ phù hợp trước khi chạy | P0 |
| TC02 | Empty/null tạo crash hoặc dữ liệu hỏng; precondition | Fit X=[],y=[]; biến thể X hoặc y null/rỗng, cả Unfit và Trained | Exception đúng loại, message chỉ input không hợp lệ; không publish; snapshot/input không đổi | P1 |
| TC03 | Sai alignment, silent truncation; invariant số mẫu | Fit X=[1,2,3,4,5],y=[3,5,7,9] | Exception về mismatch; không truncate hoặc zip ngầm; giữ state | P1 |
| TC04 | Sai cấu hình domain; precondition | Nếu GD: rate 0, âm, NaN/Inf, kiểu sai; epochs 0, âm, fractional, bool; test riêng từng biến | Exception theo contract; message nêu tham số sai; không compute/publish; state cũ. Rate dương lớn hữu hạn không mặc nhiên invalid, xem TC08 | P1/N/A có điều kiện |
| TC05 | Float comparison quá chặt hoặc quá lỏng | Oracle tolerance absolute-only 1e-6: (0.3,0.30000000004), (1000000,1000000.01), (0,1e-9); kiểm tra helper/metric so sánh tại scale phù hợp | Sai lệch lần lượt ~4e-11, 0.01, 1e-9: PASS, FAIL, PASS. Với relative tolerance riêng, ngưỡng scale theo expected; gần 0 cần absolute floor | P1 |
| TC06 | Fit lỗi giữa training làm hỏng state; failure atomicity | Trained w=2,b=1; valid X=[1,2,3],y=[4,7,10]; inject sentinel error sau candidate weight compute, trước bias hoàn tất/publish; biến thể Unfit | Exception đúng sentinel, state trước-sau như nhau; predict sau lỗi [3,5,7]; chưa từng fit thì vẫn Unfit. Chi tiết §4 | P0 |
| TC07 | Predict đọc mixed snapshot khi fit/publish đồng thời; invariant | Old (2,1), candidate new (3,1); dùng barrier/event kiểm soát interleaving; predict X=[1,2,3] giữa candidate computation và quanh commit | Mỗi predict đọc snapshot thống nhất, chỉ [3,5,7] hoặc [4,7,10] tùy linearization; nếu bắt đầu và hoàn tất trước publish thì chỉ old; sau publish chỉ new. Kiểm chứng cả failed retrain chỉ giữ old | P0 |
| TC08 | Valid config hoặc data nhưng dự đoán kém; chất lượng | Giữ split; fit CB mean(y_train) và LR trên Train; đánh giá cùng Dev theo evaluation-plan. Nếu GD, thử config kém hợp lệ như epochs nhỏ hoặc rate lớn trong phạm vi contract | Không coi poor config là invalid-input; kết quả được đo và báo cáo; finite valid snapshot hoặc lỗi training rõ ràng nếu không thể publish, giữ state tốt. Quality gate đề xuất trong evaluation-plan cần chốt trước thực thi; không xem Test holdout | P1 |

P0 là thứ tự ưu tiên người học khi nguồn lực giới hạn (TC07, TC06, TC01), không có nghĩa P1 có thể bỏ qua mọi chất lượng. Đánh giá impact/likelihood định tính: TC07 rất cao/cao trong môi trường concurrent, TC06 cao/có thể cao, TC01 rất cao/trung bình theo bài làm; chưa có dữ liệu sự cố để lượng hóa likelihood. Khả năng phát hiện lỗi khác likelihood. Nếu chỉ chạy 3 ca, vẫn còn residual risk ở validation, config, tolerance, chất lượng; chỉ cân nhắc release khi mitigation liên quan được xác minh và owner chấp nhận rủi ro. Với T2612-25, ưu tiên triển khai tất cả ca áp dụng; TC08 quality gate là điều kiện riêng, không phải unit-test correctness.

## 3. Numerical oracle chi tiết (TC01/05)

Dữ liệu tự luận:
| x | actual | prediction | absolute error | squared error |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 2 | 3 | 1 | 1 |
| 2 | 7 | 5 | 2 | 4 |
| 3 | 10 | 7 | 3 | 9 |

MAE = 6/3 = 2; MSE = 14/3. Hai giá trị khác nhau nên nếu implementation swap MAE/MSE, ít nhất một assert fail. Không lấy predicted của implementation để sinh expected metric; fixture predictions được tính tay.

Ví dụ assertion minh họa (không phải runnable test vì API chưa có):
```python
assert pred == pytest.approx([3.0, 5.0, 7.0], rel=0, abs=1e-9)
assert mae == pytest.approx(2.0, rel=0, abs=1e-9)
assert mse == pytest.approx(14 / 3, rel=1e-6, abs=1e-6)
```
Tolerance trên là đề xuất cho fixture float64 đơn giản; không làm tròn expected 14/3. Absolute hữu ích gần zero, relative hữu ích khi scale lớn; pytest.approx chấp nhận nếu một trong hai ngưỡng thỏa. Chốt theo data type, miền giá trị, yêu cầu độ chính xác, runtime; không nới ngưỡng để làm test pass. Tolerance unit correctness không phải SLA chất lượng model.

## 4. Fault injection chi tiết (TC06)

1. Tạo state trained đã biết (2,1); snapshot đầy đủ status, parameters và metadata nếu có; predict fixture có oracle [3,5,7].
2. Fit với dữ liệu hợp lệ X=[1,2,3], y=[4,7,10] (đường y=3x+1). Giữ validator thật, ghi trace sau khi nó hoàn thành thành công. Dùng spy/wrapper quanh compute_weight ghi sự kiện khi đã trả candidate và xác nhận bước này thực sự xong.
3. Dùng seam Resolver/dependency hoặc monkeypatch tại compute_bias (hay bước tương đương của thuật toán sau khi candidate weight có kết quả) ném ArithmeticError sentinel. Ghi trace và xác minh thứ tự validator OK → candidate weight returned → bias fault; verify không gọi publish, không gọi post-compute validation/evaluation chưa tới. Không nhầm validator đầu vào với post-validation. Nếu pipeline tính đồng thời vector tham số, inject lỗi sau khi tạo phần candidate nhưng trước commit ở seam tương đương; không ép production tách thuật toán để phù hợp tên hàm giả định.
4. Assert fit phát sinh lỗi sentinel (hoặc exception domain đã chốt có cause tương ứng); snapshot sau lỗi bằng snapshot trước; version/checkpoint không đổi nếu có; predict vẫn [3,5,7]. Nếu state Unfit ban đầu, không có fitted params và predict vẫn báo lỗi.
5. Control run cùng valid input không inject: fit thành công theo thuật toán đã chốt, state trained hợp lệ. Kiểm tra thử một biến thể partial publish cố ý trong test isolation ở T2612-25, test phải fail, khôi phục rồi chạy hồi quy. Đừng chỉ kiểm tra log hoặc exception mà bỏ qua state.

## 5. Concurrency và test bổ sung cho contract

TC07 dùng synchronization events/barrier, không dùng sleep làm chứng minh lịch chạy. Ít nhất: pause retrain tại candidate, predict before publish xác thực old; release publish rồi predict new; lặp với fault để old được giữ. Kiểm tra điểm đọc snapshot và publish để tránh mixed read ngay trong predict; test nhiều interleaving có kiểm soát không chứng minh mọi interleaving. Nếu dùng lock, không chờ predict hoàn tất khi lock đang giữ tạo deadlock test; kiểm tra predict bị block rồi release và kiểm tra snapshot hợp lệ, dùng timeout chẩn đoán. Nếu có nhiều writer, chốt chính sách riêng trước khi cam kết hỗ trợ.

Bổ sung nhánh từ design (AI đề xuất, dưới TC01/02/06): predict trước fit -> exception, state Unfit; predict empty/nonfinite/wrong shape hoặc fit nonfinite -> exception và state không đổi; success fit không mutate X/y, success predict không mutate params/status; trained invariant đủ finite w,b. Số mẫu tối thiểu/constant X và kiểu dữ liệu cụ thể cần chốt theo thuật toán, thêm ca lỗi hoặc xử lý degenerate đúng contract thay vì đoán.

## 6. Execution và Definition of Done

- [x] Có ca correctness, invalid input, config, tolerance, failure atomicity, concurrency, quality, mapping contract/risk/expected.
- [x] Có numerical oracle tính tay và lý do thiết kế ca lỗi, hai ca bổ sung đã review.
- [x] Evidence và điểm có tách phần AI; đóng T2612-22 về thiết kế.
- [ ] T2612-24/25: chốt API/algorithm, error types, test framework (pytest hoặc unittest), fixture/seams, tolerance; chuyển thành test thực thi và ghi kết quả thực tế/CI.
- [ ] T2612-25: kiểm tra biến thể lỗi có chủ đích và gate hồi quy.
- [ ] T2612-28: mở holdout sau khi khóa cấu hình theo evaluation plan.

Practical Application repo thật là Optional / Not Started; không phải DoD hay dependency cho T2612-23. Không có kết quả test PASS runtime trong tài liệu này; chỉ có bài thiết kế đã được review.

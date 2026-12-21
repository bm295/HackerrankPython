# T2612-20 — Software Contract & Module Design

- Lịch: 20/12/2026; evidence ghi nhận 19/12/2026 (theo ngày phiên làm việc, thực hiện trước lịch).
- Phụ thuộc: T2612-18 (đã hoàn thành). Liên kết: PU-03, P28-02/04, PA-07.
- Phạm vi: bài thiết kế module Linear Regression, không phải code đã triển khai hay test đã chạy.
- Trạng thái: hoàn thành Definition of Done; người học xác nhận đã đọc nguồn Design by Contract ngày 19/12/2026.
- Thời lượng học: chưa ghi nhận. Trợ giúp: AI ra đề, chấm từng câu, phản biện và gợi ý; người học tự trả lời từng câu, phản biện lại cách chấm và bổ sung sau phản hồi. Các câu sau diễn ra sau nhận xét của các câu trước, không phải bài đánh giá hoàn toàn không AI.

## 1. Đề bài và cách đánh giá

Bối cảnh đã làm rõ sau Q1: thiết kế module Linear Regression để dự đoán giá trị số; `fit(X, y)` huấn luyện, `predict(X)` dự đoán bằng mô hình đã huấn luyện. Module xử lý dữ liệu thiếu/không hợp lệ, caller nhận biết lỗi, có khả năng kiểm thử độc lập. Kiểu X/y, lưu trạng thái, thông báo lỗi, tổ chức module và hành vi huấn luyện lại là quyết định thiết kế, không phải yêu cầu được ấn định. Cho phép nêu giả định hoặc yêu cầu làm rõ.

Rubric bài tập được AI đề xuất: 0 sai/chưa hiểu, 1 hiểu một phần, 2 đáp ứng phần lớn, 3 đáp ứng đầy đủ và lập luận hợp lý. Ngưỡng đề xuất 18/24, không phải ngưỡng chính thức của chiến lược. Điểm ghi theo lịch sử thực tế; không dùng để thay đổi baseline T2612-18 hay kết luận tiến bộ/retention.

## 2. Bài làm gốc, bổ sung và phản biện

Các câu trả lời trong blockquote dưới đây được giữ nguyên (kể cả lỗi chính tả). Phần tổng hợp/nhận xét của AI được tách riêng.

### Q1 — Input/Output Contract

**Đề gốc:** Đầu vào và đầu ra của fit và predict là gì?

**Bài gốc:**

> fit: đầu vào X và y, đầu ra là mô hình đã huấn luyện
> predict: đầu vào X, đầu ra là kết quả dự đoán

**Điểm ban đầu:** 2/3. AI yêu cầu kiểu, shape, số feature và semantics trả về model.

**Phản biện của người học:**

> đề bài không rõ về kiểu dữ liệu của X làm sao tôi trả lời?

**Chấm lại:** 3/3. AI thừa nhận đã áp thêm yêu cầu ngoài phạm vi; kiểu X/y và cách fit trả model mới hay cập nhật state là quyết định thiết kế. Không sửa bài gốc.

### Q2 — Precondition

**Đề đã chỉnh:** Xác định các điều kiện cần được thỏa mãn trước khi thực hiện fit(X, y) và predict(X). Giải thích tại sao các điều kiện đó cần thiết.

**Bài gốc:**

> - dữ liệu cần huấn luyện phải tồn tại, không null
> - số lượng mẫu của X khớp với số lượng giá trị mục tiêu của y
> - giá trị đầu vào phải hợp lệ, không rỗng, không vô hạn...

**Điểm ban đầu:** 2/3. AI nhận xét thiếu lý do và điều kiện riêng của predict (model đã fit và feature tương thích). Người học hỏi vì sao cần hai tiêu chí này; AI giải thích dựa trên wording của đề.

**Bổ sung của người học:**

> lý do:
>
> - dữ liệu đầu vào phải tồn tại không rỗng, vì không có mẫu dữ liệu thì không thể huấn luyện mô hình
> - số lượng mẫu của X và mục tiêu của Y cần tương thích để mỗi mẩu ánh xạ 1-1 với nhãn mục tiêu
> - giá trị đầu vào phải hợp lệ để tiến hành huấn luyện được, nếu không thì thuật toán không xử lý được

**Chấm lần hai:** 2.5/3 (điểm lẻ do AI tự ghi nhận lập luận bổ sung, khác rubric số nguyên). Người học hỏi lại đề có yêu cầu trạng thái trước predict và tính tương thích X khi dự đoán không.

**Chấm cuối:** 3/3. AI thu hẹp phạm vi đánh giá để tránh trùng Q5 và không áp thêm shape/feature cụ thể. Đây là điều chỉnh phạm vi chấm, không chứng minh người học đã tự nêu đầy đủ mọi precondition của predict. Khi đặc tả thực thi, trạng thái fitted và feature compatibility vẫn phải được xử lý.

### Q3 — Postcondition

**Đề:** Sau khi fit(X, y) thực hiện thành công, module phải đảm bảo điều gì về kết quả huấn luyện? Sau khi predict(X) thực hiện thành công, module phải đảm bảo điều gì về kết quả dự đoán? Hãy nêu các cam kết đối với caller. Phạm vi: chỉ sau thành công.

**Bài gốc:**

> Sau khi fit(X, y) thực hiện thành công: trả lại trạng thái mô hình đã huấn luyện thành công, và không làm thay đổi giá trị đầu vào.
> Sau khi predict(X) thực hiện thành công: trả về giá trị dự đoán có số luợng tương thích số lượng đầu vào. không làm thay đổi trạng thái mô hình trước đó

**Điểm ban đầu và cuối:** 3/3. AI ghi nhận cam kết về side effects: input immutable khi fit, state không đổi khi predict; đây là lựa chọn của contract này, không phải bắt buộc mọi Linear Regression.

### Q4 — Invariant

**Đề:** Hãy xác định ít nhất một điều kiện bất biến của dữ liệu hoặc trạng thái mô hình. Giải thích tại sao điều kiện này cần được duy trì trong mọi trạng thái hợp lệ của module.

**Bài gốc:**

> điều kiện: sau khi huấn luyện xong thì bộ tham số đầu vào vẫn cần tồn tại đủ
> Lý do: nếu trạng thái hợp lệ bị phá vỡ thì kết quả dự đoán sẽ bị sai lệch

**Điểm ban đầu:** 2/3 vì thuật ngữ “bộ tham số đầu vào” có thể là training data hoặc model parameters; training data không nhất thiết cần giữ sau fit.

**Làm rõ của người học:**

> Làm rõ câu Q4: Tôi muốn nói đến các tham số mô hình sau khi huấn luyện (weights, bias).

**Điểm cuối:** 3/3. AI diễn giải bất biến có điều kiện: nếu state Trained thì weights/bias phải đầy đủ. Không đòi tham số fitted ở state Untrained.

### Q5 — State Management

**Đề:** Thiết kế hành vi module khi (a) caller gọi predict trước khi fit thành công; (b) mô hình đã huấn luyện thành công nhưng lần fit tiếp theo thất bại. Mô tả trạng thái mô hình, cách caller nhận biết lỗi và giải thích lựa chọn. Không áp đặt cơ chế xử lý lỗi cụ thể.

**Bài gốc:**

> a) trạng thái mô hình = chưa huấn luyện. Caller trả về error exception.
> lý do: tracing error để debug root cause lỗi vì sao trạng thái mô hình chưa thành công.
> b) cần rollback về trạng thái mô hình hợp lệ trước đó. Caller cũng vẫn cần có error handling để tìm root cause vì sao fit mới thật bại.

**Điểm ban đầu và cuối:** 3/3. AI nhận xét Failure Atomicity là mục tiêu hợp lý; module phát sinh exception, caller nhận và xử lý. Rollback là cam kết mong muốn, chưa chứng minh luôn thành công.

### Q6 — Module Boundary

**Đề:** Bạn sẽ phân chia module Linear Regression thành những thành phần nào? Trách nhiệm của từng thành phần là gì? So sánh phương án này với việc viết toàn bộ chức năng trong một script. Nêu ít nhất một ưu điểm và một nhược điểm của phương án tách module. Không bắt buộc pattern hoặc kiến trúc cụ thể.

**Bài gốc:**

> Validator: kiểm tra điều kiện đầu vào
> Resolver: tính toán tham số và tính dự đoán
> State store: trạng thái mô hình
> Coordinator: điều phối workflow chung và error handling
>
> ưu điểm: dễ kiểm soát từng service và có coordinator điều phối chung
> nhược điểm: phải có cơ chế điều phối workflow chung và chi phí kiểm soát các service

**Điểm ban đầu và cuối:** 3/3. AI ghi nhận separation of concerns, trách nhiệm tương đối rõ, encapsulation và orchestration; dễ kiểm thử độc lập hơn, đổi lại tăng chi phí tổ chức/điều phối. Với thực nghiệm nhỏ có thể dùng class/module nội bộ, không cần service phân tán.

### Q7 — Verification

**Đề:** Dựa trên contract đã thiết kế, đưa ra một ví dụ sử dụng hợp lệ và một ví dụ không hợp lệ. Với mỗi ví dụ, mô tả đầu vào hoặc trạng thái ban đầu, thao tác thực hiện, kết quả mong đợi và cách kiểm chứng kết quả. Không yêu cầu viết hoặc chạy code kiểm thử.

**Bài gốc:**

> Hợp lệ:
> - Đầu vào: X, y hợp lệ, trạng thái unfit
> - Thao tác: fit (x, y) rồi predict (X_train)
> - Kết quả mong đợi: trạng thái successful fit, predict trả dự đoán đúng theo X_train
> - Kiểm chứng: trạng thái successful, output expected, input immutable
>
> Không hợp lệ:
> - Đầu vào: X, y hợp lệ, trạng thái unfit
> - Thao tác: fit (x, y) rồi predict (X_train)
> - Kết quả: caller nhận error, trạng thái unfit
> - Kiếm chứng: error exception log, trạng thái unfit

**Điểm ban đầu:** 2/3. Hai kịch bản chưa có điều kiện phân biệt thành công/lỗi.

**Bổ sung của người học:**

> Với ví dụ không hợp lệ: X,y hợp lệ nhưng thuật toán sai cũng có thể dẫn đến error

**Điểm cuối:** 3/3. AI chấp nhận kịch bản internal failure sau khi đã nêu nguyên nhân; fit thất bại thì không tiếp tục predict trong cùng luồng thành công, trạng thái vẫn unfit, caller nhận exception. Có thể dùng fault injection để kiểm chứng. Lưu ý: đây là ca thất bại với input hợp lệ, không phải ví dụ input sai; phần tổng hợp AI bên dưới bổ sung cả ca vi phạm contract rõ ràng theo TODO.

### Q8 — Design Decision

**Đề:** Dựa trên thiết kế của bạn, hãy nêu (a) một quy tắc thiết kế; (b) một ngoại lệ đối với quy tắc thiết kế và lý do chấp nhận ngoại lệ đó; (c) một giả định chưa được kiểm chứng và cách bạn dự định kiểm chứng giả định này.

**Bài gốc:**

> a) quy tắc: always have validator for input
> b) exception: nếu số lượng input quá lớn so với khả năng xử lý performance hiện tại, có thể trust 1 tập input thay vì chạy all. Lý do ưu tiên performance thay vì chịu delay output.
> c) giả định rollback luôn thành công để trả về trạng thái trước đó. Tuy nhiên thực tế rollback vẫn có thể sai. Kiểm chứng bằng cách snapshot trạng thái trong state store để kiểm tra rollback thực tế thế nào.

**Điểm ban đầu và cuối:** 3/3. AI ghi nhận phân biệt rule, exception và unverified assumption. Sampling có thể bỏ lọt input sai; không được âm thầm làm yếu contract. Cần phân loại validation bắt buộc toàn bộ và kiểm tra bổ sung có thể sampling; ngoại lệ phải có giới hạn, lý do, bằng chứng và contract rõ. Snapshot trước/sau rollback là phương pháp hợp lý, bổ sung fault injection để chủ động tái hiện lỗi.

## 3. Kết quả đánh giá và giới hạn

| Câu | Chấm lần đầu | Các lần bổ sung/chấm lại | Điểm cuối |
| --- | ---: | --- | ---: |
| Q1 | 2 | 3 (sửa tiêu chí ngoài đề) | 3 |
| Q2 | 2 | 2.5 (bổ sung lý do), 3 (thu hẹp phạm vi chấm) | 3 |
| Q3 | 3 | — | 3 |
| Q4 | 2 | 3 (làm rõ weights/bias) | 3 |
| Q5 | 3 | — | 3 |
| Q6 | 3 | — | 3 |
| Q7 | 2 | 3 (làm rõ internal failure) | 3 |
| Q8 | 3 | — | 3 |
| **Tổng** | **20/24** | | **24/24** |

20/24 là tổng các điểm chấm lần đầu từng câu, không phải một bài thi độc lập cô lập vì câu sau có thể chịu ảnh hưởng phản hồi trước đó. 24/24 là kết quả cuối sau đối thoại, làm rõ, điều chỉnh rubric/phạm vi và phản biện AI; đạt ngưỡng đề xuất. Không suy ra mức tăng năng lực 4 điểm hoặc thay baseline. Điểm mạnh quan sát được: contract, side effects, state, trade-off, chủ động chất vấn phạm vi đề và giả định rollback. Cần củng cố độ chính xác của precondition predict, oracle độc lập, validation bắt buộc và xử lý rollback thất bại.

## 4. Tổng hợp thiết kế (AI biên tập từ bài làm, bổ sung được ghi rõ)

### Contract và state

| | fit(X, y) | predict(X) |
| --- | --- | --- |
| Input | X, y tồn tại, không rỗng, giá trị số hợp lệ và hữu hạn, số mẫu X bằng số target y | X tồn tại, không rỗng, giá trị hợp lệ/hữu hạn; phải tương thích feature đã fit (AI bổ sung) |
| State trước | Unfit hoặc Trained | Trained, đủ tham số (từ Q4/Q5) |
| Kết quả thành công | Model/trạng thái Trained hợp lệ; không thay đổi X/y | Một dự đoán cho mỗi mẫu; không thay đổi state |
| Lỗi | Exception cho caller; giữ Unfit nếu chưa từng fit, giữ model tốt trước đó nếu retrain lỗi | Exception nếu chưa fitted hoặc input sai; không sửa state |

Kiểu dữ liệu/shape, số mẫu tối thiểu cho thuật toán đã chọn, kiểu trả về API cụ thể và loại exception là quyết định chi tiết chưa chốt. Không cam kết dự đoán đúng tuyệt đối hoặc loss bằng 0. Invariant: Trained kéo theo bộ tham số weights/bias tồn tại đầy đủ; AI đề xuất còn phải hữu hạn và tương thích kích thước feature. Không đặt trained trước khi tham số hợp lệ.

State transitions: Unfit -> fit thành công -> Trained V1; Unfit -> predict hoặc fit lỗi -> Unfit + exception; Trained V1 -> fit thành công -> Trained V2; Trained V1 -> fit lỗi -> giữ/khôi phục V1 + exception. AI khuyến nghị compute candidate riêng rồi publish khi tất cả validation pass để giảm nhu cầu rollback; nếu không xác minh được state trước sau lỗi thì fail closed, không predict từ state nghi hỏng. Đây là đề xuất review, chưa triển khai.

### Ranh giới module

```mermaid
flowchart TD
    Caller --> Coordinator
    Coordinator --> Validator
    Coordinator --> Resolver
    Coordinator --> StateStore[State Store]
```

- Validator: kiểm tra preconditions và dữ liệu; không huấn luyện.
- Resolver: tính parameters/prediction; không điều phối workflow.
- State Store: quản lý trạng thái và tham số; không xử lý thuật toán.
- Coordinator: public fit/predict, điều phối, xử lý lỗi, bảo toàn state.
- Trade-off: so với một script, chia trách nhiệm giúp cô lập test và thay đổi; tăng chi phí interface/điều phối. Giữ logical modules trong một process cho thực nghiệm nhỏ là gợi ý AI, tránh overengineering.

### Rule / exception / unknown

Rule từ người học: luôn có Validator. Exception đề xuất: sampling vì performance. AI review: chỉ áp dụng kiểm tra bổ sung có tính thống kê nếu có điều kiện/rủi ro được duyệt; các invariant cốt lõi (số mẫu khớp, finite values, đủ feature, state hợp lệ) không được bỏ qua nếu contract yêu cầu. Chưa có đo performance nên ngoại lệ sampling chưa được chấp thuận triển khai. Unknown: rollback luôn thành công; kiểm chứng snapshot state trước fit và sau lỗi, chủ động fault injection. Không coi log đơn thuần là chứng minh rollback thành công.

## 5. Phương pháp kiểm chứng (kế hoạch, chưa thực thi)

| Case | Input/state và action | Expected độc lập | Cách kiểm chứng |
| --- | --- | --- | --- |
| Hợp lệ (Q7, AI cụ thể hóa ví dụ) | Unfit; fit ví dụ tuyến tính X=[1,2,3], y=[3,5,7], predict X_train; giả định ordinary least squares có intercept, dữ liệu một feature | Theo phép tính tay y=2x+1, kết quả [3,5,7] trong tolerance xác định sau; Trained, input không đổi, state không đổi qua predict | So expected tính tay với output, snapshot/so sánh input trước-sau, kiểm tra state và tham số |
| Vi phạm contract (AI bổ sung) | Unfit; X có 3 mẫu, y chỉ 2; gọi fit | Exception, không có kết quả huấn luyện, Unfit | So số lượng trực tiếp; assert exception và state |
| Internal failure (Q7 làm rõ) | Unfit, X/y hợp lệ; mô phỏng Resolver ném lỗi lúc fit | Exception cho caller, vẫn Unfit | Fault injection, kiểm tra exception/log và state |
| Trạng thái sai (Q5) | Unfit; gọi predict | Exception, vẫn Unfit | Assert lỗi và state |
| Retrain thất bại (Q5/Q8) | Trained V1; snapshot tham số/state, mô phỏng lỗi fit lần 2 | Exception, giữ V1 nếu khôi phục thành công | So snapshot trước/sau; thử dự đoán input cố định; kiểm tra cả tình huống rollback lỗi |
| Invariant (Q4) | Mô hình Trained | Có weights/bias đầy đủ theo contract | Assert presence và kích thước theo cấu trúc đã chốt; không cho publish state Trained nếu vi phạm |

Ví dụ số và test oracle ở đây là minh họa do AI bổ sung, không phải bài tự làm của người học. Chốt tolerance, thuật toán, kiểu dữ liệu, test plan chi tiết ở T2612-22. Triển khai ở T2612-24/25; không tuyên bố có test pass.

## 6. Nguồn và điều kiện đóng task

- [Chiến lược AI 2028 — PA-07 và S06](../../../AI_ARCHITECTURE_STRATEGY_2028.md): bối cảnh nội bộ cho rules/exception/evidence, kiểm chứng và phục hồi. S06 có trong chiến lược, chưa có xác nhận riêng người học đã đọc cho T2612-20.
- **Nguồn đã đọc (người học xác nhận ngày 19/12/2026):** Eiffel — [Design by Contract](https://www.eiffel.com/values/design-by-contract/). Liên hệ với bài đánh giá: precondition (Q2), postcondition (Q3), invariant (Q4), trách nhiệm caller/module và kiểm chứng contract (Q5/Q7). Đây là liên hệ do AI tổng hợp, không phải ghi chú đọc nguyên văn của người học.
- [Chỉ mục nguồn học](../../sources/INDEX.md): lưu xác nhận nguồn.

- [x] Có câu trả lời thiết kế gốc, phản biện/bổ sung tách riêng, mức trợ giúp và điểm.
- [x] Có contract, state, invariant và lý do tổ chức code.
- [x] Có ví dụ và phương pháp kiểm chứng (phân biệt phần người học và AI).
- [x] Có rule/exception/unknown.
- [x] Xác nhận nguồn phù hợp về contract/kiểm thử đã đọc.
- [x] Đóng TODO khi đủ toàn bộ điều kiện.

Không yêu cầu code/test thực thi cho ngày 20/12; các mốc kế tiếp không thay đổi.

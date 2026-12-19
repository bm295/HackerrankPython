# T2612-21 — Evaluation Plan: Simple Linear Regression

- Lịch 21/12/2026; thiết kế và chuẩn bị dữ liệu trước lịch (19/12/2026).
- Phụ thuộc: T2612-19; liên kết PU-02, P28-01/03.
- Thiết kế do người học quyết định; AI hiện thực hóa bộ sinh dữ liệu, kiểm tra cấu trúc/khả năng tái lập và lập tài liệu. Xem [evidence gốc và điểm 20/21](../../evidence/2026-12-19-t2612-21.md).
- Phạm vi: thiết kế và dữ liệu, chưa triển khai LR, chưa fit bất kỳ mô hình nào, chưa đo MSE trên dữ liệu thực nghiệm.

## 1. Objective và giả thuyết

Một mô hình tuyến tính một feature có thể học quy luật sinh dữ liệu tốt hơn baseline dự đoán hằng trên dữ liệu chưa dùng để fit. Người học cần giải thích metric, phân chia tập, tính độc lập của đánh giá và phân biệt khả năng khớp Train với generalization. Đây là thực nghiệm giáo dục nhỏ trên dữ liệu tổng hợp, không đại diện cho dữ liệu kinh doanh.

## 2. Dataset design

| Thông số | Giá trị đã chốt |
| --- | --- |
| Số mẫu | 300 |
| Feature X | Uniform(-10, 10) |
| Ground truth | y = 2.5 X + 4 + e |
| Noise e | Normal(mean = 0, std = 1.5), độc lập với X trong mô hình sinh dữ liệu |
| Seed | 42 |
| Train / Development / Test | 210 / 45 / 45 (70% / 15% / 15%) |
| Schema | sample_id (int, duy nhất), x (float), y (float) |

Mỗi mẫu sinh X rồi e từ bộ sinh số giả ngẫu nhiên; tính y và gán ID 1–300. Shuffle đúng một lần sau khi sinh toàn bộ mẫu, chia theo số lượng cố định; không chia theo giá trị y. Quy luật kỳ vọng E[y|X] = 2.5X + 4; noise mô phỏng sai số không giải thích bằng X, không phải biện pháp ngăn overfitting. sample_id chỉ kiểm tra split, không dùng làm feature. Không lưu e thành feature/target bổ sung.

## 3. Dataset splits

| Tập | File | Mục đích |
| --- | --- | --- |
| Train | [train.csv](data/train.csv) | Fit LR và baseline; fit preprocessing nếu cần |
| Development | [development.csv](data/development.csv) | So sánh và lựa chọn cấu hình, không fit tham số trực tiếp |
| Test | [test.csv](data/test.csv) | Chỉ đánh giá cuối sau khi khóa cấu hình ở T2612-28 |

Giữ nguyên split giữa các phương pháp. ID không trùng và toàn bộ 300 ID thuộc đúng một tập. Test được sinh/kiểm tra cấu trúc tự động nhưng không phân tích nội dung, metric hay phân phối để điều chỉnh. CSV Test có trong Git theo yêu cầu tái lập; đây là holdout theo quy trình, không phải dữ liệu mù bảo mật. Không mở để xem nhãn hoặc chọn mô hình trước T2612-28.

## 4. Constant baseline và metric

Tính c = mean(y_train) từ 210 nhãn Train; dự đoán c cho mọi X ở mọi tập. Baseline độc lập LR và là dự đoán hằng tối ưu theo MSE trên Train. Không tính c từ Dev/Test.

MSE = sum((y_i - y_hat_i)^2) / n. Dùng cùng công thức và cùng dòng đánh giá, cùng đơn vị target gốc, cho LR và baseline; nhỏ hơn là tốt hơn. Bình phương phạt sai số lớn, vì vậy cần đọc thêm sai lệch/outlier khi phân tích, không thay đổi metric theo kết quả Test.

Ví dụ tính tay từ [bài luyện](../../evidence/2026-12-19-t2612-21.md): với y=[2,4,6,8], CB=[5,5,5,5], LR=[3,4,5,9], MSE_CB=20/4=5 và MSE_LR=3/4=0.75, giảm 85% trên ví dụ này. Không phải dữ liệu thực nghiệm.

Với oracle biết đúng w=2.5, b=4, MSE kỳ vọng = Var(e) = 1.5^2 = 2.25 (không làm tròn trong báo cáo). Baseline oracle dự đoán mean tổng thể E[y]=4, MSE kỳ vọng = 2.5^2 * (20^2 / 12) + 2.25 = 210.5833..., tức mức giảm lý thuyết khoảng 98.93%. Baseline học mean hữu hạn và LR học tham số hữu hạn không nhất thiết đạt đúng các mốc oracle; MSE thực tế có biến động lấy mẫu. Không dùng oracle parameters làm tham số fitted.

## 5. Evaluation protocol và chống leakage

1. T2612-21: cố định script, version, seed, split và metric trước mọi kết quả mô hình.
2. T2612-22: đặc tả test contract độc lập với output code; không lấy Test holdout làm bộ oracle cho test phần mềm.
3. T2612-24/25: triển khai fit/predict theo [design.md](design.md); fit CB và LR chỉ bằng Train. Không cần scaling cho thực nghiệm một feature nếu phương pháp giải phù hợp; nếu cần preprocessing, fit chỉ trên Train rồi dùng đúng state này transform Dev/Test, không fit lại. Không dùng sample_id hoặc noise làm feature.
4. T2612-24/26: dùng Train để kiểm tra quá trình fit; dùng cùng Dev và MSE để so sánh, chọn cấu hình và thử thay đổi lượng Train theo lịch. Nếu có hyperparameter, học lại w,b trên Train khi đổi cấu hình, không tối ưu w,b trực tiếp bằng Dev.
5. T2612-28: khóa phiên bản code, cấu hình và các tham số đã fit chỉ từ Train; chạy cả CB/LR trên cùng Test một lần để xác nhận. Ghi tất cả kết quả kể cả không tốt, không quay lại tối ưu trên Test. Nếu đổi mô hình sau Test, cần một holdout độc lập mới cho kết luận tiếp theo.
6. Báo cáo cho mỗi tập: số mẫu, MSE CB, MSE LR, mức giảm tương đối (chỉ khi MSE CB > 0), và chênh lệch Train/Dev/Test; ghi w,b và giới hạn. Nếu thao tác biến đổi y, đánh giá sau khi đưa dự đoán về đơn vị y ban đầu.

## 6. Success criteria

Tiêu chí của người học: MSE LR trên Dev thấp hơn rõ rệt CB, MSE Test gần phương sai noise, không có chênh lệch lớn giữa các tập; đối chiếu w,b với ground truth để phát hiện sai lệch/underfitting. MSE tương tự giữa các tập tự nó không chứng minh không underfit/overfit.

Để lượng hóa trước khi chạy, AI đề xuất các ngưỡng chẩn đoán cho bài luyện (chưa phải ngưỡng được người học xác nhận hoặc bảo đảm thống kê):
- LR giảm MSE >= 90% so với CB trên Dev và Test.
- MSE LR Test trong [1.125, 3.375] (0.5–1.5 lần phương sai noise); chênh lệch tuyệt đối MSE LR giữa các tập không quá 2.25.
- |w - 2.5| <= 0.1 và |b - 4| <= 0.5 khi học từ Train; so trên đơn vị gốc.
- Nếu lệch ngưỡng: ghi kết quả, kiểm tra lỗi dữ liệu/code, giả định hoặc biến động lấy mẫu. Không sửa ngưỡng dựa trên Test đã mở. Chốt ngưỡng với người học trước khi đánh giá, không biến ngưỡng chẩn đoán thành bằng chứng nhân quả/độ tin cậy ngoài bộ dữ liệu.

## 7. Reproducibility và verification

Toolchain: CPython 3.12.16 (đã dùng kiểm chứng); chỉ standard library. Dùng random.Random(42), uniform, gauss và shuffle theo thứ tự cố định trong [generate_data.py](generate_data.py); CSV UTF-8, LF, float .17g. Seed không bảo đảm byte-identical giữa mọi phiên bản Python/nền tảng; snapshot CSV dưới Git là mốc tham chiếu.

Tại thư mục này, chạy:

```sh
python --version
python generate_data.py
python -m unittest -v test_data_generation
```

Lệnh sinh lại sẽ ghi đè ba CSV bằng cùng cấu hình. Để không ghi đè snapshot, dùng `python generate_data.py --output-dir /path/to/new/directory`.

Kiểm chứng thực tế (19/12/2026): CPython 3.12.16; **3/3 checks PASS** trong [test_data_generation.py](test_data_generation.py):
- Sinh hai bộ dữ liệu độc lập cho kết quả giống từng byte ở cả ba split.
- Schema đúng; 210/45/45 dòng dữ liệu; 300 ID duy nhất và đầy đủ, không giao nhau, X trong khoảng, X/y hữu hạn.
- Snapshot CSV khớp byte-for-byte với dữ liệu sinh lại.

| CSV | SHA-256 |
| --- | --- |
| train.csv | 5823c9650cfafdf82476af96a4b0930e81f97177bb2cc4a7e9f02aa0725ad084 |
| development.csv | a4d281f8d40868f0a1ea8d61aa3d420b5237b6171ef859a95c614805f4fc8ad3 |
| test.csv | 10ade7364173c9ffaa62c87d861e7f51bc760507889c75c067be8f8d5e1fabd8 |

Checks chỉ về construction, không phải test contract LR (T2612-22/25); không fit CB/LR, không tính MSE trên bất kỳ split nào. Cấu trúc hợp lệ và reproducibility không chứng minh thống kê độc lập hay khả năng dự đoán. Không thay đổi baseline năng lực/retention.

## 8. Definition of Done cho T2612-21

- [x] Có bài tự luận, thiết kế và phản hồi riêng; điểm 20/21 (95.24%).
- [x] Có dữ liệu hoặc cách sinh cố định, cả script và 3 snapshot CSV, đã kiểm tra split/reproducibility.
- [x] Có metric, ví dụ tính tay, định nghĩa baseline từ Train, protocol tránh leakage và so sánh công bằng.
- [x] Test giữ lại cho mốc cuối; chưa có kết quả mô hình.
- [x] Sẵn sàng cho T2612-22 (thiết kế test), không thay thế các task triển khai/đánh giá sau.

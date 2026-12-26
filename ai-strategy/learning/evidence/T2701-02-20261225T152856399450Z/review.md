# T2701-02 · Chuẩn bị ngày 25/12/2026

Ngày 26/12/2026, nhánh `experiment/t2701-02-clearance` đã vào `master` qua commit merge `636fc98`. Worktree tạm đã gỡ. T2701-03 dùng hai binary lưu trong `D:/Code/childhoodgame/analysis`. Quyết định ngày 07/01 là giữ hay hoàn nguyên thay đổi sau khi xem kết quả A/B.

Commit gốc `3376690`, commit ứng viên `83636754e93b3aa967b93384f7c241a7331f38e7`.

Lần đầu [Ollama trả về hai dòng rời](../T2701-01-20261225T130449605478Z/review.md). Lần thứ hai [llama3.2:3b](verification.json) tạo [bản vá](candidate.patch) thêm mã vào lateral và thiếu dòng xóa. Dùng [bản vá do Codex tạo](codex-clearance.patch) sau hai lần thử. git apply --check đạt. Thay đổi duy nhất trong logic là CLOSE_LANE_CLEARANCE từ 22 lên 24.

Trên bản gốc, test mới thất bại với boss action 4, dx = -124, dy = 23. Bot đi sang phải, kỳ vọng né lên. Sau khi áp dụng bản vá, cả 24 tổ hợp đạt. Test cũ widens_lane_before_running_past_an_approaching_boss thất bại vì vẫn kỳ vọng chạy ngang tại độ lệch 22. Đã cập nhật để xác nhận bot tiếp tục né ở 22 và chạy ngang ở 24.

cargo test --locked đạt 201/201. git diff --check và cargo build --release --locked đều đạt.

Binary ứng viên `D:/Code/childhoodgame/analysis/t2701-02/bajie.exe`. Cùng thư mục có `strategy.rs` và `candidate-hashes.json`.

Binary gốc `D:/Code/childhoodgame/analysis/bajie-ollama-collection-20261221-221530-904657/bajie.exe`. Hash bản gốc nằm trong `collection.json`.

SHA-256 của binary ứng viên 21C4C15437DF6ECBE420C5584931D208AE627DA9DEF2776DC4A4F04C3514C16B

Chưa chạy gameplay A/B. Cần đo số lần bị bắt để kiểm chứng giả thuyết.

## Đối chiếu quyết định trên telemetry ngày 26/12/2026

Codex chạy test Rust tạm trên bản sao của crate Bajie. Hai phiên bản dùng mã chiến thuật từ commit 3376690 và 8363675, đối chiếu với hai file strategy.rs đã lưu. Cả hai test đều chạy thành công. Dữ liệu đầu vào là lượt development-00000 trong analysis/bajie-ollama-collection-20261221-221530-904657, file gourd_telemetry.jsonl của lượt 1797941956292. SHA-256 của log là bceacc283958f40578bc0608f37159ddc939ac8bea8ea6f9265ff748ef991753.

Dùng cấu hình của lượt ghi log với BAJIE_SUCTION=20, BAJIE_CLEARANCE=13, BAJIE_REAR_DISTANCE=29, BAJIE_ALIGNMENT=4 và BAJIE_BYPASS_MS=450. Lượt A/B ngày 03/01 dùng BAJIE_SUCTION=19 cho cả hai bản.

Đọc liên tiếp 548 bản ghi từ 31,3754554 giây sau khi hồi sinh đến 41,134309 giây, ngay trước lần bị bắt đầu tiên. Khởi tạo chiến thuật mặc định khi rear_frames=0 và entry trống. Mỗi bước sử dụng thời gian, người chơi, boss và danh sách đối thủ từ log. Kiểm tra điều kiện giữ mục tiêu và phản công hộ vệ trước khi gọi decide(). Cả 548 bước đều đi vào decide(). Bản 22 khớp 548/548 lệnh đã ghi. Bản 24 đổi 96/548 lệnh. Khác biệt đầu tiên ở 35,0585483 giây, khi dx=-49 và dy=22, từ đi phải sang đi lên.

| Thời điểm (giây) | dx | dy | Boss | Ngưỡng 22 | Ngưỡng 24 |
| --- | ---: | ---: | --- | --- | --- |
| 40,1590431 | -1 | 22 | Quay phải, action 4 | Trái | Lên |
| 40,1765360 | -5 | 22 | Quay phải, action 4 | Xuống | Xuống |

Chạy riêng từng điểm với trạng thái mặc định cũng cho hai kết quả trên. Khi boss quay phải, dx=-5 đã thuộc phía sau theo điều kiện dx <= -5. Ở dx=-1, ngưỡng 24 kích hoạt né do 22 < 24. Ngưỡng 22 yêu cầu độ lệch nhỏ hơn 22.

Cả hai bản nhận cùng tọa độ đã ghi ở mỗi bước. Lệnh mới không làm thay đổi dữ liệu đầu vào của bước tiếp theo. Cần đo gameplay A/B để biết số lần bị bắt có giảm hay không.

### Dấu hiệu trước khi bị bắt

Codex kiểm tra log gourd_telemetry.jsonl của 3 lượt development và 14 lượt train trong cùng bộ dữ liệu. Mỗi lần bị bắt là một lần bộ đếm captures tăng. Trong development, chỉ 1/8 lần bị bắt có boss đổi hướng trong 1 giây trước đó. Trong 122 lần boss đổi hướng khi bot còn hoạt động, HP dương và chưa bị bắt, chỉ 1 lần dẫn đến bị bắt trong 1 giây kế tiếp.

Đếm mỗi lần bot mới thỏa đồng thời các điều kiện sau. Bot còn hoạt động, HP dương, chưa bị bắt, boss ở action 4, |dx| < 125, |dy| <= 10 và bot ở phía sau theo điều kiện rear của chiến thuật. Chỉ đếm lúc chuyển từ ngoài vào vùng này. Đối chiếu số lần bị bắt trong 0,5 giây tiếp theo.

| Dữ liệu | Lần vào vùng | Lần vào vùng có bị bắt trong 0,5 giây | Lần bị bắt có dấu hiệu trước đó |
| --- | ---: | ---: | ---: |
| Development | 19 | 8 | 8/8 |
| Train | 123 | 21 | 21/21 |

Ngưỡng 10 và cửa sổ 0,5 giây được chọn sau khi xem development. Dùng chúng để quan sát các lượt A/B mới. Tách số lần đi vào vùng khỏi tỷ lệ bị bắt sau khi vào vùng để phân biệt hai khả năng. Bot có thể ít đi vào vùng hơn hoặc thoát được nhiều hơn khi đã vào vùng. Tiêu chí quyết định giữ hay hoàn nguyên vẫn dựa trên kế hoạch T2701-03 và T270107.

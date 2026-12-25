# T2701-02 · Chuẩn bị ngày 25/12/2026

Nhánh experiment/t2701-02-clearance trong D:/Code/childhoodgame-t2701-02, gốc 3376690, ứng viên 83636754e93b3aa967b93384f7c241a7331f38e7.

Lần đầu [Ollama trả về hai dòng rời](../T2701-01-20261225T130449605478Z/review.md). Lần thứ hai [llama3.2:3b](verification.json) tạo [bản vá](candidate.patch) thêm mã vào lateral và thiếu dòng xóa. Dùng [bản vá do Codex tạo](codex-clearance.patch) sau hai lần thử. git apply --check đạt. Thay đổi duy nhất trong logic là CLOSE_LANE_CLEARANCE từ 22 lên 24.

Trên bản gốc, test mới thất bại với boss action 4, dx = -124, dy = 23. Bot đi sang phải, kỳ vọng né lên. Sau khi áp dụng bản vá, cả 24 tổ hợp đạt. Test cũ widens_lane_before_running_past_an_approaching_boss thất bại vì vẫn kỳ vọng chạy ngang tại độ lệch 22. Đã cập nhật để xác nhận bot tiếp tục né ở 22 và chạy ngang ở 24.

cargo test --locked đạt 201/201. git diff --check và cargo build --release --locked đều đạt.

Binary D:/Code/childhoodgame-t2701-02/west_dos_bot/west_dos_bot/bajie/target/release/bajie.exe

SHA-256 21C4C15437DF6ECBE420C5584931D208AE627DA9DEF2776DC4A4F04C3514C16B

Chưa chạy gameplay A/B. Cần đo số lần bị bắt để kiểm chứng giả thuyết.

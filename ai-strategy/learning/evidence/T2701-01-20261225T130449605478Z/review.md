# T2701-01 · 01/01/2027 · AI

Chạy trước ngày 25/12/2026 với llama3.2:3b trên Ollama local, mất 182,5 giây. [Prompt](prompt.txt) · [Phản hồi](response.json) · [Thời gian, SHA-256 và đối chiếu](verification.json)

Đối chiếu với [development.csv](../../../../../childhoodgame/analysis/bajie-ollama-collection-20261221-221530-904657/development.csv). Cả 12 giá trị trong phản hồi đều khớp.

| Lượt | HP boss | Số lần chết | Số lần bị bắt | HP mất |
| --- | ---: | ---: | ---: | ---: |
| development-00000 | 155 | 1 | 3 | 172 |
| development-00001 | 155 | 2 | 3 | 218 |
| development-00002 | 170 | 3 | 2 | 324 |

Ollama dự đoán di chuyển sang phải ở cả ba mốc 124, 125 và 126. Trường rust_diff chứa hai dòng mã rời, thiếu bản vá unified diff. Ba lượt development có cấu hình khác nhau nên chưa đủ để kết luận tác động của việc tăng khoảng né.

## Giả thuyết đã chọn ngày 25/12/2026

Trong [decide](../../../../../childhoodgame/west_dos_bot/west_dos_bot/bajie/src/stages/stage1/enemies/enemy_18581_gourd.rs#L111), tăng CLOSE_LANE_CLEARANCE từ 22 lên 24 sẽ khiến Bát Giới né theo chiều sâu sớm hơn khi đứng trước boss ở |dx| < 125. Dự đoán số lần bị bắt giảm trong thử nghiệm A/B.

Dùng trạng thái mới, boss quay trái tại x = 2000, depth = 0, Bát Giới đứng trên đất, action = 0, không bị bắt, không có lính. Giữ BAJIE_CLEARANCE = 13 và BAJIE_SUCTION = 19. Kiểm tra riêng boss action 4 và 64.

- Với dx = -124, dy = 23, bản gốc bỏ qua nhánh né vì 23 < 22 sai. Bản mới vào nhánh né vì 23 < 24 đúng và trả về Move("up"). Với dy = -23, dự đoán Move("down").
- Với dx = -125 hoặc -126, ngưỡng tối thiểu 24 không áp dụng. Với dx = 124, 125 hoặc 126, Bát Giới ở sau boss. Dự đoán hành động giống bản gốc ở các ca này.

Giả thuyết do Codex đề xuất dựa trên mã Rust. Chưa chạy kiểm thử hay gameplay.

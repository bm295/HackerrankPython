# Dự án thực hành AI — West bot Bát Giới

**Ngày đánh giá 21/12/2026 · Bắt đầu theo TODO 24/12/2026**

## Mục tiêu

Xây dựng vòng lặp học và cải tiến cục bộ để Rust bot Bát Giới chơi hết game West và tiến tới trình độ người chơi giỏi. Bot Ngộ Không là nguồn tham khảo về route, nhận diện và chiến thuật; cần đo riêng Bát Giới vì nhân vật có hành vi và đòn đánh khác. Toàn bộ code mới kể từ quyết định 21/12 đặt tại `D:/Code/childhoodgame`; ai-strategy lưu tài liệu, bài tự luận và liên kết evidence.

## Hiện trạng và tính khả thi

| Hạng mục | Kiểm tra hiện trạng 21/12 | Đánh giá |
| --- | --- | --- |
| Rust bot | `west_dos_bot/west_dos_bot/bajie/src/stages/` có stage1; README mô tả các checkpoint và route đến boss hồ lô | Có nền tảng để mở rộng từng encounter; cần kiểm kê route thực tế, mọi stage và kết thúc game |
| Ngộ Không | `west_dos_bot/west_dos_bot/wukong/` có controller, combat, navigation, cave, city và các chiến thuật chuyên biệt | Tái sử dụng contract chung và kiến thức gameplay phù hợp; cần xác minh coverage thực tế |
| Thu dữ liệu | `game_bot_agent/learn_bajie_ollama.py` có baseline, telemetry, snapshot/hash source, nhãn và đề xuất có evidence ID | Khả thi cao cho vòng lặp một checkpoint |
| Tìm chiến thuật | `game_bot_agent/bajie_evolution.py` có mutation, ranking và lựa chọn policy; batch learning đã có | Dùng làm đối chứng cho phương án Ollama |
| Huấn luyện | `game_bot_agent/bajie_finetune.py` và README mô tả LoRA CPU, GGUF, import Ollama, đánh giá theo episode | Có đường triển khai; chưa đo chất lượng gameplay của model đã train |
| Sinh code | Đề xuất hiện tại có file/change/reason/validation, xuất proposal.json, codex_input.json và CODEX.md; luồng gourd đầy đủ gọi Codex | Cần thêm output patch Rust thực thi được và bộ điều phối kiểm chứng local |
| Máy local | Ollama 0.40.22, llama3.2:3b, codex-local:latest và hai model bajie-finetuned hiện diện; RAM khoảng 32 GiB, Intel Iris Xe | Thử model nhỏ trước; đo tốc độ inference/train/game trên CPU, chi phí RAM và thời gian; chưa đo throughput |

Tên model `codex-local` là tên model Ollama cục bộ; cần kiểm tra nguồn/digest và chọn model chạy hoàn toàn local. Tuyệt đối không gọi Codex CLI/API hay dịch vụ AI cloud trong quá trình thu dữ liệu, huấn luyện, sinh patch và chạy thử. Codex có thể giúp thiết kế/viết công cụ khi người học chủ động yêu cầu; công cụ đã xây phải chạy độc lập.

Khả thi cao cho cải tiến theo encounter, có điều kiện cho tự động sửa Rust đáng tin cậy, và chưa thể cam kết trình độ người chơi giỏi/full game trước khi có checkpoint, bộ đo chuẩn và dữ liệu đủ đa dạng. Ollama phục vụ inference và model import; dùng pipeline Python/PEFT local để cập nhật trọng số nếu cần. Tài liệu: [JSON schema Ollama](https://docs.ollama.com/capabilities/structured-outputs), [Import model](https://docs.ollama.com/import), [PEFT](https://huggingface.co/docs/transformers/peft).

## Kiến trúc thực nghiệm

1. Runner giữ phiên bản game, DOSBox, checkpoint, seed/cấu hình và binary; chạy nhiều episode với timeout. Ghi state quan sát được, hành động, HP, vật phẩm, enemy, tiến độ, tử vong, thời gian, lỗi runtime. Tạo checkpoint cho từng encounter và route nối stage.
2. Dữ liệu lưu episode ID, checkpoint, code/model digest, policy, state/action/outcome, nhãn giả thuyết và kết quả kiểm chứng. Chia theo cả episode/checkpoint/scenario để tránh leakage từ các frame gần nhau. Giữ test độc lập, đánh giá sau khi đã đóng băng ứng viên, không gửi test vào prompt/huấn luyện hay tuning.
3. Bắt đầu với rule baseline hiện tại, tìm kiếm tham số/evolutionary search hiện có và Ollama đọc source liên quan (Rust Bát Giới, phần Ngộ Không tương ứng, test, telemetry tốt/xấu). Model tạo ứng viên có evidence ID, file/symbol, lý do, unified diff Rust hoặc nội dung thay thế chính xác, dự kiến tác động. Output JSON schema và trường insufficient_evidence. Lưu các ứng viên thất bại cùng kết quả để vòng sau học từ sai sót.
4. Orchestrator Python chạy local; kiểm tra schema, hash source, phạm vi file, patch apply, compile, cargo test và regression. Dùng worktree/branch ứng viên, giới hạn timeout/lượt sửa và giữ champion. Không cho ứng viên sửa bộ chấm điểm, checkpoint, game binary hoặc test để lách tiêu chí. Lỗi compile trả về Ollama trong ngân sách sửa.
5. Chạy A/B cùng điều kiện trên development, lưu kết quả đo thực tế, chỉ nhận thay đổi khi cải thiện mục tiêu và vượt gate. Tiếp tục collect → learn → propose Rust diff → build → play → evaluate → accept/reject cho đến khi đạt gate hoặc hết budget; resume từ manifest. Nếu bão hòa, thu thêm scenario, xem reward hoặc đổi phương pháp. Người học review diff và quyết định merge.
6. Thử mô hình học từ dữ liệu thật: hồi quy dự đoán HP loss, classification chọn hành động, policy search tối ưu reward. Sau đủ episode và cặp patch/kết quả đã kiểm chứng, thử LoRA trên CPU để Ollama đề xuất code tốt hơn. So base với fine-tuned trên cùng development và test độc lập; loss chỉ đo fit nhãn. Nếu đủ điều kiện, thử imitation learning từ replay người chơi và RL cho policy dựa trên state/action/reward/reset; đo sample efficiency trước khi mở rộng. Rust bot tiếp tục thực thi gameplay thời gian thực, Ollama thực hiện cải tiến giữa các episode.

## Gate đề xuất (chốt số trước khi chạy)

- G0: một encounter chạy lại được với telemetry chính xác, đo biến động baseline và tốc độ máy. Pilot 3–5 episode, đo thời gian; sau đó chọn số lượt đủ để so sánh, tăng khi biến động cao.
- G1: Ollama sinh được Rust diff có thể áp dụng, compile/test và chạy A/B tự động; chứng minh đường lỗi reject/rollback/resume, không gọi Codex trong vòng lặp.
- G2: stage 1 hoàn chỉnh từ mở màn đến transition thực, không bỏ qua encounter; lặp lại từ checkpoint đa dạng; tỷ lệ qua stage cao, HP/time không hồi quy ngoài tolerance đã chốt theo baseline. Đề xuất khởi điểm 90% qua stage trên ít nhất 20 lượt độc lập.
- G3: mở rộng từng stage theo danh mục route/encounter đã xác minh, đánh giá lại các stage trước và route nối; full game từ new game đến màn kết thúc, không reload checkpoint giữa lần chấm full game. Đề xuất tỷ lệ hoàn thành ≥90% trên ít nhất 20 lượt ở cấu hình đánh giá chốt trước.
- G4: đối chiếu với nhiều replay người chơi giỏi Bát Giới ở cùng điều kiện, ưu tiên tỷ lệ thắng, tử vong, HP mất, thời gian, điểm/vật phẩm nếu liên quan. Đề xuất tỷ lệ thắng không thấp hơn benchmark quá 5 điểm phần trăm, median HP mất và thời gian trong 10% benchmark; điều chỉnh ngưỡng trước test theo game và biến động. Nếu thiếu replay người chơi giỏi thì chỉ kết luận mức hoàn thành và cải thiện so với baseline, chưa kết luận đạt trình độ người chơi giỏi.

Mốc dự kiến: tháng 12 thiết kế và pilot; Q1/2027 khép vòng lặp local và cải thiện stage 1; Q2 thử model học/fine-tune có đối chứng và mở rộng encounter; Q3 mở rộng route cùng retrieval source/evidence; Q4 tích hợp full game, kiểm thử độc lập và đối chiếu người chơi giỏi. Tiến độ phụ thuộc thời gian chạy thực tế, dữ liệu và gate, có thể đạt sớm hoặc cần kéo dài. Các task học vẫn theo 30–45 phút/ngày, chạy máy tự động ngoài buổi học, không thêm bài coding ở repo khác.

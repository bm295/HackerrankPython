# Nhật ký luyện System Design, Software Design & System Architecture

Nguồn: [.skills/architecture-coach/SKILL.md](.skills/architecture-coach/SKILL.md). Xem [rubric](.skills/architecture-coach/references/assessment.md) và [Adaptive Learning](.skills/architecture-coach/references/adaptive-learning.md) trước khi thêm hoặc tổng hợp kết quả.

Chỉ cập nhật khi người học đồng ý lưu dữ liệu tóm tắt vào repo. Không lưu lời giải đầy đủ, thông tin dự án nội bộ, mã nguồn riêng, định danh khách hàng, hay thông tin cá nhân. Điểm là chỉ số luyện tập, không phải xác suất đỗ phỏng vấn/chứng chỉ.

Mức độ khởi đầu của mỗi competency chưa được đánh giá: 3/10. Mỗi dòng là một lần trả lời, không phải điểm tổng của một track. Đọc theo thứ tự dòng để khôi phục mức độ, chỉ áp dụng lần trả lời độc lập đã chấm. Trình bày điểm thô theo ID (ví dụ SD3=4/3), thay đổi mức độ riêng theo ID và ngày ôn theo ID. Không chèn dữ liệu minh họa vào lịch sử thực tế.

| Question/Case ID | Attempt ID / parent | Ngày | Track | Bối cảnh khái quát | Loại câu | Selection tag | Primary ID | Độ khó /10 | Trạng thái | Điểm theo competency /4 | Kết quả | Điểm bài /100 | Mức trước→sau & kết quả theo ID | Ngày ôn theo ID | Bài tiếp theo | Nhận xét / hiệu chỉnh |
|---|---|---|---|---|---|---|---|---:|---|---|---|---:|---|---|---|---|
| AC-20261222-001 | A1 | 2026-12-23 | System Design | Capacity planning | Single Choice | mixed/breadth | SD1 | 3 | independent | SD1=4 | correct | 100 | SD1: 3→4 (correct) | SD1: 2026-12-30 | LD1: 3/10, Multiple Choice | Xác định đúng lưu lượng đỉnh, công suất hữu dụng và số instance tối thiểu. |
| AC-20261223-002 | A1 | 2026-12-23 | Software Design | Phân rã trách nhiệm thành phần | Multiple Choice | mixed/breadth | LD1 | 3 | independent | LD1=4 | correct | 100 | LD1: 3→4 (correct) | LD1: 2026-12-30 | AR1: 3/10, Short Essay | Phân tách trách nhiệm theo lý do thay đổi; giữ điều phối qua abstraction, không tách triển khai quá mức. |
| AC-20261223-003 | A1 | 2026-12-23 | Architecture | Quality attributes và hoạt động offline | Short Essay | mixed/breadth | AR1 | 3 | independent | AR1=4 | correct | 100 | AR1: 3→4 (correct) | AR1: 2026-12-30 | SD2: 3/10, Single Choice | Liên kết yêu cầu đo được với quyết định, trade-off và kiểm thử lỗi; cần làm rõ ACK sau commit, freshness đầu-cuối và backpressure ở mức cao hơn. |

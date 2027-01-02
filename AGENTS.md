# Quy tắc Git cho Codex

Áp dụng cho mọi thay đổi trong repo này.

1. **Người dùng quyết định việc commit.** Chỉ commit khi người dùng yêu cầu rõ ràng cho phần việc đó. Người dùng quyết định thời điểm, phạm vi và nhánh nhận commit. Việc hoàn thành task, qua test hoặc kết thúc ngày làm việc không tự cấp quyền commit.
2. **Bắt đầu công việc mới từ `master` mới nhất.** Kiểm tra `git status --short --branch` và dùng `git fetch origin` để đối chiếu với `origin/master`. Nếu `master` local đang chậm hơn và có thể cập nhật an toàn, dùng `git merge --ff-only origin/master` trên `master` sạch. Nếu có commit local hoặc lịch sử phân kỳ, bảo toàn công việc và báo tình trạng cho người dùng trước khi tích hợp.
3. **Giữ công việc đang dở.** Với thay đổi mới độc lập, tạo nhánh hoặc worktree từ `master` đã cập nhật. Khi tiếp tục cùng task, giữ các chỉnh sửa chưa commit. Dùng worktree riêng nếu cần tách công việc. Không tự stash, reset hoặc ghi đè thay đổi của người dùng.
4. **Khi hoàn thành, báo kết quả để người dùng quyết định.** Kiểm tra diff, chạy test phù hợp và báo các tệp đã sửa, kết quả kiểm thử và trạng thái Git. Mặc định để thay đổi trong cây làm việc, không tự stage hay commit.
5. **Commit, merge và push là các quyết định riêng.** Khi được yêu cầu commit, chỉ stage và commit đúng phạm vi đã được giao. Chỉ commit trực tiếp lên `master` khi người dùng chỉ định `master`. Chỉ merge nhánh công việc hoặc push khi có yêu cầu riêng. Sau thao tác, kiểm tra trạng thái Git và báo mã commit, nhánh liên quan.
6. **Mã thử nghiệm.** Lưu diff, test và kết quả để người dùng đánh giá. Giữ chiến thuật thử nghiệm riêng cho tới khi đạt tiêu chí chấp nhận và được người dùng duyệt. Giữ binary, log và dữ liệu sinh ra theo quy tắc ignore của repo.

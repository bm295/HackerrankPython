# Quy tắc Git cho Codex

Áp dụng cho mọi thay đổi trong repo này, theo ngày làm việc tại Asia/Saigon.

1. **Bắt đầu từ `master` mới nhất.** Trước mỗi thay đổi, kiểm tra `git status --short --branch`, cập nhật thông tin từ `origin` bằng `git fetch origin` và đồng bộ `master` bằng `git merge --ff-only origin/master` khi đang ở `master`. Nếu có commit local, giữ chúng. Nếu lịch sử phân kỳ, xử lý việc đồng bộ trước khi bắt đầu.
2. **Mỗi thay đổi có điểm xuất phát mới.** Làm trực tiếp trên `master` hoặc tạo nhánh mới bằng `git switch -c <tên-nhánh> master`. Nếu cần giữ công việc đang dở, dùng worktree riêng từ `master`. Kể cả khi sửa tiếp cùng một tính năng, lấy lại mã từ `master` hiện tại. Dùng nhánh cũ và snapshot cũ để đối chiếu lịch sử hoặc tái hiện thử nghiệm.
3. **Hoàn thành trong ngày nào thì đưa vào `master` ngày đó.** Kiểm tra diff và chạy các test phù hợp. Chỉ stage tệp thuộc task. Nếu làm trên `master`, commit trực tiếp. Nếu làm trên nhánh riêng, commit rồi quay về `master`, đồng bộ và merge trong cùng ngày. Một commit chỉ nằm trên nhánh riêng chưa hoàn tất quy trình.
4. **Xác nhận trước khi kết thúc.** Kiểm tra commit đã nằm trên `master`, kiểm tra trạng thái Git và báo mã commit cùng kết quả kiểm thử. Nếu còn lỗi, xung đột hoặc thiếu phê duyệt cần thiết, ghi rõ phần đang dở và nguyên nhân. Giữ nguyên thay đổi của người dùng. Chỉ push khi được yêu cầu.
5. **Mã thử nghiệm.** Ghi lại mã hoặc bản vá và test của thử nghiệm đã hoàn thành trong Git cùng ngày. Chỉ đưa chiến thuật vào đường chạy chính khi đã đạt tiêu chí chấp nhận của task. Giữ binary, log và dữ liệu sinh ra theo quy tắc ignore của repo.

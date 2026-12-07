# Kiểm chứng Git/GitHub

Kiểm tra chỉ đọc ngày 07/12/2026 qua GitHub REST API và lịch sử git của repository được cung cấp.

- Repo: [Quyved/toolshop-automation-nhomquybao](https://github.com/Quyved/toolshop-automation-nhomquybao).
- Visibility từ API: public.
- Nhánh main: protected=true. Chỉ xác nhận nhánh có bảo vệ; không có quyền đọc đầy đủ ruleset chi tiết.
- Base commit trước các thay đổi local: 67ecbf10b01aca24cb783ce7c67af4904a16af3d.
- Lịch sử có tác giả Quyved, Boima và caohoangphuocbao. Tên sinh viên trong README là thông tin kế thừa, không suy đoán danh tính từ username.

| PR | Nội dung | Đã merge |
|---|---|---|
| [#1](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/1) | Sprint 1: framework and smoke tests | 2026-11-11T13:43:37Z |
| [#2](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/2) | Add API, route and functional UI tests for Sprint 2 | 2026-11-17T17:30:28Z |
| [#3](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/3) | Feature/bao sprint2b | 2026-11-23T14:20:16Z |
| [#4](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/4) | Add BDD feature and CI workflow | 2026-11-24T10:57:13Z |
| [#5](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/5) | Feature/bao sprint3b | 2026-12-01T10:47:31Z |

Lượt CI được API trả về gần nhất: [run 46630103627](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/46630103627), conclusion=success, head=67ecbf1. Đây là CI của mã trên GitHub, **không phải CI của thay đổi local mới**.

Nhánh hoàn thiện: `feature/complete-project-requirements`. Đã xác minh kết nối GitHub là tài khoản Quyved và có quyền push. PR/CI cho bản mới đang được chuẩn bị; chưa ghi nhận CI mới thành công. Các PR cũ và lịch sử main được giữ nguyên.

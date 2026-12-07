# Kết quả kiểm chứng bản hoàn thiện local

Ngày thực hiện: 07/12/2026, múi giờ Asia/Bangkok (UTC+7). Hệ thống: Windows, Python 3.14.2; dependencies đúng requirements.txt. Nguồn kiểm thử công khai, không phải Docker giả lập kết quả.

| Phiên chạy | Tổng ca | Passed | Failed | Error | Thời gian (giây) | Bắt đầu (UTC+7) |
|---|---:|---:|---:|---:|---:|---|
| prod-chromium | 37 | 37 | 0 | 0 | 219.082 | 2026-12-07T16:11:22.459267+07:00 |
| prod-webkit | 37 | 37 | 0 | 0 | 218.901 | 2026-12-07T16:11:22.574938+07:00 |
| buggy-chromium | 37 | 23 | 14 | 0 | 216.016 | 2026-12-07T16:11:22.666083+07:00 |
| smoke-chromium | 6 | 6 | 0 | 0 | 20.825 | 2026-12-07T16:16:48.037504+07:00 |


Không dùng rerun ở các lượt số liệu này; mỗi test chạy một lần. Mỗi phiên dùng -n 2. Các assertion được giữ nguyên giữa PROD/BUGGY. Lượt smoke lọc đúng 6 ca bằng -m smoke.

- PROD: `BASE_URL=https://practicesoftwaretesting.com`, `API_URL=https://api.practicesoftwaretesting.com`, ROUTE_PREFIX rỗng, schema modern, localStorage, nav-menu.
- BUGGY: `BASE_URL=https://with-bugs.practicesoftwaretesting.com`, `API_URL=https://api-with-bugs.practicesoftwaretesting.com`, ROUTE_PREFIX=/#, schema legacy, sessionStorage, nav-user-menu.
- Cùng lệnh: `python -m pytest --browser <browser> -n 2 --tracing retain-on-failure --screenshot only-on-failure --html=<report>.html --self-contained-html --junitxml=<report>.xml`.
- Môi trường kiểm chứng nạp trực tiếp các plugin từ requirements và tắt tự nạp plugin Python toàn hệ thống, để tránh plugin anyio không liên quan. Không thay hành vi/assertion của suite.
- Trace API đã kiểm tra bên trong ZIP có APIRequestContext fetch action và resource phản hồi; trace UI có thao tác và snapshot. Không xem file trace chỉ có context header là bằng chứng.
- `source_manifest.json` ghi SHA-256 của file nguồn đã kiểm thử. Conftest được chuẩn hóa một dòng trắng cuối file sau chạy, không thay câu lệnh.

## Artifact mới

Thư mục `ket-qua-kiem-thu/` nằm cạnh project trong bản bàn giao: HTML self-contained, XML JUnit, log và thư mục buggy chứa toàn bộ screenshot/trace của lượt cuối. `bug_index.json` ánh xạ 10 vấn đề tới trace và checksum. Không đưa thư mục runtime vào git.

![PROD Chromium: báo cáo pytest-html mới](screenshots/prod-current.png)
![Trace Viewer: trace giỏ hàng của lượt BUGGY mới](screenshots/trace-viewer-current.png)

## Kiểm chứng bổ sung trên CI Ubuntu/Docker

[CI run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390) đã chạy trên commit nguồn `cf900bc7b5c4aa9dd9822882b0042e2dff61c721`. Chromium 37 passed, Firefox 37 passed, WebKit 37 passed; cả bốn artifact được upload. Xem [CI_RESULTS.md](CI_RESULTS.md).

Firefox local từng không khởi động được trong Windows sandbox, nhưng Firefox CI Ubuntu đã kiểm chứng xanh. Máy local không có Docker CLI; Docker đã được xác minh trên runner GitHub.

BUGGY Docker có 22 passed/15 failed/15 rerun. So với BUGGY công khai, ca footer mở tab mới thất bại thêm vì image cũ không có link GitHub; ghi là khác biệt môi trường, không cộng bug.

Không tạo báo cáo Word/PDF riêng. HTML test, BUG_REPORT và README là tài liệu kỹ thuật theo đề.

## Hoàn thiện assertion API

Ba hàm kiểm tra 4xx đã bổ sung `expect(response).not_to_be_ok()` và vẫn kiểm tra chính xác status 401/404/422. Sau thay đổi đã chạy lại nguyên bộ suite: PROD Chromium 37/37, PROD WebKit 37/37, BUGGY Chromium 23 passed và 14 failed. Số liệu và artifact phía trên thuộc lượt chạy mới này.

# Checklist đối chiếu đề

Ngày 07/12/2026. Đây là trạng thái có bằng chứng, không phải tự chấm điểm.

| Mục | Trạng thái | Bằng chứng |
|---|---|---|
| 3.1 POM | Đạt | BasePage, locator thuộc Page Object, không assertion trong pages, data-test qua fixture session autouse |
| 3.2 UI | Đạt local | 22 ca, đủ 6 nhóm, slider, upload 0 byte và tab mới |
| 3.3 Data-driven | Đạt | 3 hàm parametrize; tìm kiếm đọc JSON |
| 3.4 Fixture/marker | Đạt local | session/function, state riêng mỗi context; smoke 6 passed |
| 3.5 API | Đạt local | 13 ca, APIRequestContext, GET/POST, 4xx, schema, token; có expect ở mọi hàm API |
| 3.6 Route | Đạt local | Chặn ảnh, mock rỗng, 500 và sửa phản hồi |
| 3.7 BDD | Đạt local | Scenario Outline và 2 Examples gọi lại POM |
| 3.8 Git/GitHub | Đạt; PR mới đã mở | Public, protected main, 5 PR merge cũ, nhiều tác giả; PR #6 đã mở |
| 3.9 Actions | Đạt trên CI mới | Docker, Ubuntu, Chromium/Firefox/WebKit, fail-fast=false, 3 trigger |
| 3.10 Artifact | Đạt local và CI mới | HTML self-contained, trace, screenshot; upload always, tên riêng và retention 7 ngày |
| 3.11 Flaky | Có cấu hình | xdist 2 worker đã chạy local; CI rerun 1 lần |
| 3.12 Regression | Đạt local và CI mới | Cùng suite/assertion: PROD 37/37 ở Chromium/WebKit, BUGGY 23 pass/14 fail |
| 3.13 Bug evidence | Đạt local | 10 vấn đề, gộp trùng, có bước tái hiện và trace/screenshot |
| Mục 4 README | Đã có bằng chứng CI mới | Phân công, cách chạy, bảng case, badge, ảnh Trace Viewer, khai báo AI |

Tải tệp xuống là điểm cộng và chưa triển khai. Không có Word/PDF báo cáo riêng. Không ghi Firefox local passed vì trình duyệt bị lỗi khởi động trong sandbox. Trạng thái PR/CI cập nhật tại GITHUB_CHECK.md.

CI đã xác minh: [run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390); Chromium/Firefox/WebKit đều 37 passed và bốn artifact upload thành công. Ảnh tóm tắt từ dữ liệu API/log được ghi rõ nguồn, không phải ảnh chụp giao diện GitHub. PR #6 còn mở để review.

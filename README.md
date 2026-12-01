# toolshop-automation-nhomquybao


![CI](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/workflows/ci.yml/badge.svg)

## Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

## Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

## Sử dụng AI

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | Copilot | Điền các trường liên hệ khác, bỏ trống subject và kiểm tra lỗi đầu tiên có hiển thị | Chỉ kiểm tra có lỗi bất kỳ, nên lỗi sai vẫn có thể làm test xanh | Kiểm tra đúng nội dung `Subject is required` | `672cff5` → `e4c44df` |
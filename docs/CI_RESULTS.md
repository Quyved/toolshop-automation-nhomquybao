# Kết quả GitHub Actions đã xác minh

- PR: [#6](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/6).
- Workflow: [CI run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390), completed/success.
- Commit mã nguồn đã kiểm chứng: `cf900bc7b5c4aa9dd9822882b0042e2dff61c721`.
- Python 3.12, ubuntu-latest; Toolshop riêng trong Docker, không chạy UI CI trên site công khai.

| Job | Kết quả test | Upload artifact |
|---|---|---|
| Chromium | 37 passed, 22.44 giây | success |
| Firefox | 37 passed, 44.65 giây | success |
| WebKit | 37 passed, 35.65 giây | success |
| BUGGY Chromium | 22 passed, 15 failed, 15 rerun | success dù job failed |

Job BUGGY có continue-on-error=true. Dấu xanh toàn workflow không có nghĩa BUGGY xanh. Cùng suite và assertion chạy ở cả hai image; lỗi được giữ để kiểm chứng khả năng phát hiện.

## Artifact thật

- [report-buggy](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16067940770) - 70,854,864 byte; hết hạn 2026-12-14T14:00:03Z.
- [report-chromium](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16067441126) - 9,967 byte; hết hạn 2026-12-14T13:57:34Z.
- [report-firefox](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16066112709) - 9,937 byte; hết hạn 2026-12-14T13:57:48Z.
- [report-webkit](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16067487094) - 9,929 byte; hết hạn 2026-12-14T14:01:07Z.


Artifact PROD có HTML self-contained. Artifact BUGGY có HTML, trace và screenshot của các lần thất bại, kể cả lần rerun. Retention là 7 ngày; cần tải về trước ngày hết hạn để lưu lâu dài.

## Phân biệt BUGGY Docker và BUGGY công khai

Trên site công khai: 23 passed, 14 failed, không rerun. Trên image Docker: 22 passed, 15 failed, 15 rerun. Ca thêm bị đỏ là `test_footer_github_link_opens_separate_tab`: footer của image BUGGY không có link GitHub. Đây là khác biệt phiên bản/môi trường, không cộng thành lỗi sản phẩm thứ 11. Mười vấn đề đã ghi trong BUG_REPORT giữ nguyên; các ca trùng vẫn chỉ tính một lỗi.

## Ảnh và nguồn bằng chứng

![Tóm tắt CI từ dữ liệu thật của GitHub API và job logs](screenshots/ci-summary-current.png)

Ảnh trên được dựng từ kết quả API/log đã xác minh, có URL và commit nguồn; không phải ảnh chụp hoặc mô phỏng giao diện GitHub. Quyền mở GitHub bằng trình duyệt bị từ chối nên không chụp giao diện đó. Artifact HTML và các liên kết run ở trên là bằng chứng gốc để kiểm tra độc lập.

![Trace Viewer thực tế của ca thành tiền giỏ hàng](screenshots/trace-viewer-current.png)

Các cập nhật tài liệu sau commit nguồn không sửa test/assertion. CI của head PR vẫn được theo dõi trước khi bàn giao.

# BUG_REPORT - Toolshop BUGGY

## Chạy kiểm thử

- **Môi trường:** site công khai PROD và BUGGY.
- **Ngày:** 2026-12-01.
- **Phiên bản test:** `93b3bce` (trước khi thêm test AI ở sprint này).
- **BUGGY:** 14 failed, 18 passed, 1 setup error.
- **PROD:** 4 failed, 28 passed, 1 setup error.
- **Lưu ý:** chỉ ghi các test xanh trên PROD và đỏ trên BUGGY; không coi mọi test đỏ là lỗi sản phẩm.
- Đây là lượt chạy local trên site công khai để thử nhanh; cần đối chiếu lại với artifact `report-buggy` sau khi workflow CI mới chạy.
- File kết quả local: `report-buggy.html` và thư mục `test-results/`.

## Danh sách lỗi

| Mã | Chức năng | Mô tả | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | Tìm kiếm sản phẩm API | API tìm kiếm trả về sản phẩm không chứa từ khóa `wrench`. | Trung bình | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | Đăng ký | Chấp nhận mật khẩu đã biết là bị rò rỉ (`Welcome01!`). | Cao | `tests/api/test_users_api.py::test_register_leaked_password_is_rejected` |
| BUG-003 | Đăng ký | Phản hồi đăng ký chứa trường `password`. | Cao | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` |
| BUG-004 | Tìm kiếm sản phẩm UI | Không hiện thông báo khi tìm kiếm không có kết quả. | Trung bình | `tests/ui/test_ui_functional.py::test_search_unknown_keyword_shows_no_results_message` |
| BUG-005 | Đăng nhập | Không hiện lỗi bắt buộc cho trường email khi gửi form trống. | Trung bình | `tests/ui/test_ui_functional.py::test_login_empty_form_shows_required_errors` |
| BUG-006 | Giỏ hàng | Thêm Claw Hammer vào giỏ thất bại và hiện thông báo lỗi. | Cao | `tests/ui/test_smoke.py::test_cart_add_claw_hammer_quantity_three_updates_badge` |

## BUG-001 - API tìm kiếm không lọc theo từ khóa

- **Chức năng:** Tìm kiếm sản phẩm qua API.
- **Môi trường:** `https://api-with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Gửi `GET /products/search?q=wrench`.
  2. Đọc mảng `data` trong phản hồi JSON.
  3. Kiểm tra tên từng sản phẩm có chứa `wrench` không.
- **Mong đợi:** Tất cả tên trả về đều chứa `wrench`.
- **Thực tế:** API trả HTTP 200 nhưng có tên không chứa từ khóa: `Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`.
- **Bằng chứng:** API test không tạo screenshot; trace local `test-results/tests-api-test-products-api-py-test-search-api-returns-only-matching-names-wrench/trace.zip`. CI sẽ upload trace vào artifact `report-buggy`.

## BUG-002 - Đăng ký chấp nhận mật khẩu đã bị rò rỉ

- **Chức năng:** Đăng ký tài khoản.
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com` / `https://api-with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Gửi `POST /users/register` với thông tin đăng ký hợp lệ.
  2. Đặt mật khẩu thành `Welcome01!`.
  3. Kiểm tra status của phản hồi.
- **Mong đợi:** HTTP 422 và lỗi xác thực trường mật khẩu.
- **Thực tế:** HTTP 201; tài khoản được tạo.
- **Test phát hiện:** `tests/api/test_users_api.py::test_register_leaked_password_is_rejected`.
- **Bằng chứng:** API test không tạo screenshot; trace local `test-results/tests-api-test-users-api-py-test-register-leaked-password-is-rejected/trace.zip`. CI sẽ upload trace vào artifact `report-buggy`.

## BUG-003 - Phản hồi đăng ký để lộ trường mật khẩu

- **Chức năng:** Đăng ký tài khoản.
- **Môi trường:** `https://api-with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Gửi `POST /users/register` với email mới và mật khẩu hợp lệ.
  2. Đọc JSON phản hồi.
  3. Kiểm tra các key ở cấp cao nhất.
- **Mong đợi:** HTTP 201 và phản hồi không có key `password`.
- **Thực tế:** HTTP 201 nhưng JSON có key `password` (giá trị được trả về là chuỗi hash).
- **Test phát hiện:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`.
- **Bằng chứng:** API test không tạo screenshot; trace local `test-results/tests-api-test-users-api-py-test-register-response-does-not-expose-password/trace.zip`. CI sẽ upload trace vào artifact `report-buggy`.

## BUG-004 - Tìm kiếm rỗng không hiện thông báo

- **Chức năng:** Tìm kiếm sản phẩm trên trang chủ.
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Mở trang chủ.
  2. Tìm kiếm `zzz-no-such-tool`.
  3. Quan sát vùng thông báo kết quả.
- **Mong đợi:** Hiện `There are no products found.` và không có thẻ sản phẩm.
- **Thực tế:** Không render thông báo `no-results` như mong đợi.
- **Test phát hiện:** `tests/ui/test_ui_functional.py::test_search_unknown_keyword_shows_no_results_message`.
- **Bằng chứng:** screenshot local `test-results/tests-ui-test-ui-functional-py-test-search-unknown-keyword-shows-no-results-message-chromium/test-failed-1.png` (bạn chép sang `docs/screenshots/BUG-004.png`); trace trong artifact CI `report-buggy` sau khi workflow chạy.

## BUG-005 - Form đăng nhập trống không báo lỗi email bắt buộc

- **Chức năng:** Xác thực form đăng nhập.
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Mở `/#/auth/login`.
  2. Để trống email và mật khẩu.
  3. Nhấn nút đăng nhập.
- **Mong đợi:** Hiện `Email is required` và `Password is required`.
- **Thực tế:** Không tìm thấy lỗi `Email is required` tại trường email.
- **Test phát hiện:** `tests/ui/test_ui_functional.py::test_login_empty_form_shows_required_errors`.
- **Bằng chứng:** screenshot local `test-results/tests-ui-test-ui-functional-py-test-login-empty-form-shows-required-errors-chromium/test-failed-1.png` (bạn chép sang `docs/screenshots/BUG-005.png`); trace trong artifact CI `report-buggy` sau khi workflow chạy.

## BUG-006 - Thêm sản phẩm vào giỏ hàng thất bại

- **Chức năng:** Thêm sản phẩm vào giỏ hàng.
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com` (test xanh trên PROD).
- **Các bước tái hiện:**
  1. Mở trang chủ và chọn `Claw Hammer`.
  2. Đặt số lượng là 3.
  3. Nhấn nút thêm vào giỏ và quan sát thông báo.
- **Mong đợi:** Sản phẩm được thêm, thông báo `Product added to shopping cart` xuất hiện và badge giỏ hàng là `3`.
- **Thực tế:** Không thêm được sản phẩm; toast hiển thị `Oeps, something went wrong.`.
- **Test phát hiện:** `tests/ui/test_smoke.py::test_cart_add_claw_hammer_quantity_three_updates_badge`.
- **Bằng chứng:** screenshot local `test-results/tests-ui-test-smoke-py-test-cart-add-claw-hammer-quantity-three-updates-badge-chromium/test-failed-1.png` (bạn chép sang `docs/screenshots/BUG-006.png`); trace trong artifact CI `report-buggy` sau khi workflow chạy.

## Không tính

- `POST /carts` trả 404 trên API BUGGY; đây là khác biệt endpoint/môi trường, không tính là lỗi nghiệp vụ trong báo cáo này.
- Các test về đăng nhập bằng token và trang tài khoản có khác biệt về route hoặc cách lưu token giữa PROD và BUGGY.
- Các test lọc/sắp xếp, trang chi tiết, và tính giá giỏ hàng có test đỏ trên PROD trong cùng lượt chạy; không đủ điều kiện xanh PROD/đỏ BUGGY nên không tính.
- Test tiếp tục mua hàng timeout trên BUGGY; chưa có bằng chứng phân biệt lỗi thật với site chậm.

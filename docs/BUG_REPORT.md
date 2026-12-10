# BUG_REPORT - Toolshop BUGGY

## Phiên kiểm chứng ngày 07/12/2026

Nhóm em chạy cùng 37 ca trên PROD và BUGGY. Không thay test/assertion giữa hai môi trường; chỉ đổi BASE_URL, API_URL, ROUTE_PREFIX, REGISTER_SCHEMA, TOKEN_STORAGE và USER_MENU_TEST_ID. File cấu hình mẫu nằm ở gốc project.

| Môi trường | Kết quả |
|---|---|
| PROD Chromium | 37 passed, 0 failed/error |
| PROD WebKit | 37 passed, 0 failed/error |
| BUGGY Chromium | 23 passed, 14 failed, 0 setup error |

14 ca thất bại được gom thành **10 vấn đề**, không cộng số lượng test đỏ thành số lỗi. Thời điểm, thời lượng và dấu vân tay mã nguồn nằm trong VALIDATION.md. Bằng chứng mới là file thực tế trong gói bàn giao; không trỏ tới một lượt CI chưa chạy.

Với ảnh: mở liên kết trong từng mục. Với trace: đường dẫn bên dưới tính từ thư mục `ket-qua-kiem-thu/` cạnh thư mục project trong bản bàn giao; dùng `python -m playwright show-trace <đường-dẫn>`. Gói ZIP giữ cấu trúc này. Bằng chứng CI mới đã có trong [artifact report-buggy](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16067940770) của [run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390); trong ZIP mở thư mục test tương ứng và trace của lần đầu hoặc retry.

## Danh sách lỗi

| Mã | Chức năng | Hành vi sai |
|---|---|---|
| BUG-001 | Tìm kiếm API | Tìm wrench trả về sản phẩm không khớp tên |
| BUG-002 | Đăng ký | Chấp nhận mật khẩu thuộc danh sách rò rỉ |
| BUG-003 | Đăng ký / dữ liệu nhạy cảm | Phản hồi đăng ký chứa trường password |
| BUG-004 | Tìm kiếm UI | Không có thông báo cho danh sách rỗng |
| BUG-005 | Xác thực | Form Login trống không báo lỗi bắt buộc của trường |
| BUG-006 | Giỏ hàng / thông báo | Thêm giỏ thành công nhưng hiện toast lỗi |
| BUG-007 | Tài khoản / header | Menu không hiện tên người dùng đã đăng nhập |
| BUG-008 | Bộ lọc giá | Sản phẩm vượt quá giá tối đa sau khi kéo slider |
| BUG-009 | Thành tiền giỏ hàng | Thành tiền dòng luôn bằng 0.00 |
| BUG-010 | Điều hướng | Nhấn Home từ Contact không trở về catalog |

## BUG-001 - Tìm wrench trả về sản phẩm không khớp tên

- **Chức năng:** Tìm kiếm API.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Gửi GET /products/search?q=wrench.
2. Đọc tên mọi phần tử trong data.

**Mong đợi:** Mọi tên sản phẩm trả về đều chứa wrench.

**Thực tế:** HTTP 200; có Adjustable Wrench nhưng đồng thời có Angled Spanner, Phillips Screwdriver và Circular Saw.

**Test phát hiện:** `test_search_api_returns_only_matching_names[wrench]`.

**Trace thực tế:** `buggy/tests-api-test-products-api-py-test-search-api-returns-only-matching-names-wrench/trace.zip`.

API không có màn hình UI; trace đã được mở file ZIP kiểm tra có request action và resource phản hồi, không dùng screenshot giả.


## BUG-002 - Chấp nhận mật khẩu thuộc danh sách rò rỉ

- **Chức năng:** Đăng ký.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Tạo email UUID mới của nhóm.
2. POST /users/register với dữ liệu địa chỉ legacy hợp lệ và password Welcome01!.

**Mong đợi:** 422; JSON có lỗi password; không tạo tài khoản.

**Thực tế:** 201; tài khoản được tạo. Đây là negative test kiểm tra chính sách, không thao tác lên tài khoản mẫu.

**Test phát hiện:** `test_register_leaked_password_is_rejected`.

**Trace thực tế:** `buggy/tests-api-test-users-api-py-test-register-leaked-password-is-rejected/trace.zip`.

API không có màn hình UI; trace đã được mở file ZIP kiểm tra có request action và resource phản hồi, không dùng screenshot giả.


## BUG-003 - Phản hồi đăng ký chứa trường password

- **Chức năng:** Đăng ký / dữ liệu nhạy cảm.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Sinh email và mật khẩu mạnh ngẫu nhiên.
2. POST /users/register.
3. Kiểm tra các key trong JSON 201.

**Mong đợi:** Phản hồi không chứa password.

**Thực tế:** Phản hồi có key password với giá trị hash. Đây là lộ hash, không kết luận là lộ mật khẩu rõ.

**Test phát hiện:** `test_register_response_does_not_expose_password`.

**Trace thực tế:** `buggy/tests-api-test-users-api-py-test-register-response-does-not-expose-password/trace.zip`.

API không có màn hình UI; trace đã được mở file ZIP kiểm tra có request action và resource phản hồi, không dùng screenshot giả.


## BUG-004 - Không có thông báo cho danh sách rỗng

- **Chức năng:** Tìm kiếm UI.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Mở trang chủ BUGGY.
2. Tìm zzz-no-such-tool.
3. Quan sát khu vực kết quả.

**Mong đợi:** Hiện There are no products found. và không có sản phẩm.

**Thực tế:** Không có thông báo no-results. Test mock danh sách rỗng cũng thất bại vì cùng hành vi này; chỉ tính một lỗi.

**Test phát hiện:** `test_search_unknown_keyword_shows_no_results_message`.

**Trace thực tế:** `buggy/tests-ui-test-ui-functional-py-test-search-unknown-keyword-shows-no-results-message-chromium/trace.zip`.

![BUG-004 - ảnh tại thời điểm test thất bại](screenshots/BUG-004.png)


## BUG-005 - Form Login trống không báo lỗi bắt buộc của trường

- **Chức năng:** Xác thực.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Mở /#/auth/login.
2. Để trống email và password.
3. Nhấn Login.

**Mong đợi:** Có đúng Email is required và Password is required.

**Thực tế:** Không tìm thấy thông báo email-error Email is required; form gửi trống không cung cấp validation mong đợi.

**Test phát hiện:** `test_login_empty_form_shows_required_errors`.

**Trace thực tế:** `buggy/tests-ui-test-ui-functional-py-test-login-empty-form-shows-required-errors-chromium/trace.zip`.

![BUG-005 - ảnh tại thời điểm test thất bại](screenshots/BUG-005.png)


## BUG-006 - Thêm giỏ thành công nhưng hiện toast lỗi

- **Chức năng:** Giỏ hàng / thông báo.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Đăng nhập tài khoản mới của nhóm.
2. Tìm hammer, mở Claw Hammer.
3. Đặt số lượng 3 và nhấn Add to cart.

**Mong đợi:** Toast Product added to shopping cart; badge là 3.

**Thực tế:** Badge đã lên 3 nhưng toast là Oeps, something went wrong. Trace ghi nhận toast lỗi; screenshot cuối cho thấy badge 3 sau khi toast đã tự ẩn. Không mô tả sai thành việc sản phẩm hoàn toàn không được thêm.

**Test phát hiện:** `test_cart_add_claw_hammer_quantity_three_updates_badge`.

**Trace thực tế:** `buggy/tests-ui-test-smoke-py-test-cart-add-claw-hammer-quantity-three-updates-badge-chromium/trace.zip`.

![BUG-006 - ảnh tại thời điểm test thất bại](screenshots/BUG-006.png)


## BUG-007 - Menu không hiện tên người dùng đã đăng nhập

- **Chức năng:** Tài khoản / header.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Tạo tài khoản QA Bot riêng và đăng nhập.
2. Lưu state rồi tạo context mới từ state.
3. Mở /#/account và đọc menu.

**Mong đợi:** My account truy cập được và menu chứa QA Bot.

**Thực tế:** Trang My account mở được nhưng menu hiện User Data not found. Test nạp token trực tiếp gặp cùng lỗi. Đã cấu hình locator nav-user-menu cho BUGGY, nên đây không phải lỗi tìm nhầm test id.

**Test phát hiện:** `test_account_page_logged_in_shows_user_menu`.

**Trace thực tế:** `buggy/tests-ui-test-ui-functional-py-test-account-page-logged-in-shows-user-menu-chromium/trace.zip`.

![BUG-007 - ảnh tại thời điểm test thất bại](screenshots/BUG-007.png)


## BUG-008 - Sản phẩm vượt quá giá tối đa sau khi kéo slider

- **Chức năng:** Bộ lọc giá.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Mở catalog và chờ dữ liệu ban đầu.
2. Kéo thumb tối đa sang trái một phần tư chiều dài track.
3. Đợi phản hồi API; đọc aria-valuenow và giá các thẻ.

**Mong đợi:** Giá tối đa giảm; mọi giá đều nằm trong khoảng đã chọn.

**Thực tế:** Lượt chạy ghi khoảng 1..44 nhưng danh sách vẫn có giá 48.41. Không assert id, tổng số sản phẩm hay giá cố định; 48.41 chỉ là giá quan sát trong bằng chứng.

**Test phát hiện:** `test_price_slider_lower_maximum_limits_visible_prices`.

**Trace thực tế:** `buggy/tests-ui-test-required-interactions-py-test-price-slider-lower-maximum-limits-visible-prices-chromium/trace.zip`.

![BUG-008 - ảnh tại thời điểm test thất bại](screenshots/BUG-008.png)


## BUG-009 - Thành tiền dòng luôn bằng 0.00

- **Chức năng:** Thành tiền giỏ hàng.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Tài khoản nhóm, context giỏ trống.
2. Tìm Combination Pliers và đọc đơn giá.
3. Thêm số lượng 2, mở giỏ và đọc line-price.

**Mong đợi:** Thành tiền = đơn giá × số lượng.

**Thực tế:** Đơn giá 14.15, số lượng 2 nhưng thành tiền 0.00 thay vì 28.30. Hai BDD Examples cũng gặp line-price 0.00; cả ba ca chỉ tính một lỗi.

**Test phát hiện:** `test_cart_line_price_equals_unit_price_times_quantity`.

**Trace thực tế:** `buggy/tests-ui-test-ui-functional-py-test-cart-line-price-equals-unit-price-times-quantity-chromium/trace.zip`.

![BUG-009 - ảnh tại thời điểm test thất bại](screenshots/BUG-009.png)


## BUG-010 - Nhấn Home từ Contact không trở về catalog

- **Chức năng:** Điều hướng.
- **Môi trường:** BUGGY công khai, Chromium; ca tương ứng xanh trên PROD.
**Các bước tái hiện:**

1. Mở /#/contact.
2. Nhấn link Home trên header.
3. Quan sát URL và nội dung trang.

**Mong đợi:** Trở về catalog và hiển thị product-name.

**Thực tế:** Vẫn ở trang Contact, không có danh sách sản phẩm. Cấu hình ROUTE_PREFIX=/# đã được dùng; không nhầm lỗi hash routing.

**Test phát hiện:** `test_navigation_home_from_contact_returns_catalog`.

**Trace thực tế:** `buggy/tests-ui-test-ui-functional-py-test-navigation-home-from-contact-returns-catalog-chromium/trace.zip`.

![BUG-010 - ảnh tại thời điểm test thất bại](screenshots/BUG-010.png)


## Phân loại và các trường hợp không cộng lỗi

- `no-results` ở test tìm kiếm thật và mock rỗng: cùng BUG-004.
- Tên tài khoản sai ở test storage state và nạp token: cùng BUG-007.
- Line-price bằng 0 ở UI và hai BDD Examples: cùng BUG-009.
- Không dùng /carts API, dữ liệu id str/int, schema đăng ký cũ, hash routing và sessionStorage: khác biệt môi trường đã xử lý trong fixture/config.
- Bản cũ không có nút Continue Shopping: không ghi thành bug nghiệp vụ; suite kiểm tra hành vi điều hướng Home có ở cả hai bản.
- Contact trên BUGGY dùng updateOn=blur: Page Object focus/chọn/Tab để mô phỏng người dùng đúng. Sau sửa thao tác, upload 0-byte có request attach-file và test xanh; không tính thành bug upload.
- Lượt PROD thử trước cắt qua 09:00 UTC (16:00 giờ Việt Nam) gặp reset dữ liệu theo giờ; tài khoản mới mất và login 401. Các lượt cuối sau reset xanh hoàn toàn. Không ghi thành lỗi sản phẩm và không đưa kết quả thử lỗi vào số liệu chính.
- Firefox local không khởi động được trong Windows sandbox (nsIWindowsRegKey.create, exit 3221225477): lỗi môi trường thực thi, không kết luận Firefox phát hiện lỗi sản phẩm.

Các giá cụ thể trong báo cáo là dữ liệu quan sát của lượt chạy, không phải hằng số dùng trong assertion. Chưa thực hiện suy đoán nguyên nhân ở tầng backend ngoài những gì trace và giao diện chứng minh.


## Đối chiếu CI Docker mới

[Run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390) trên commit nguồn `cf900bc7b5c4aa9dd9822882b0042e2dff61c721`: ba browser PROD đều 37 passed; BUGGY 22 passed, 15 failed, 15 rerun. [Artifact BUGGY](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390/artifacts/16067940770) đã upload thành công ngay cả khi test đỏ.

Ca đỏ thêm so với site công khai là `test_footer_github_link_opens_separate_tab`: footer image BUGGY không có link GitHub. Phân loại ENV-CI-001, khác biệt phiên bản/môi trường, không tính thành lỗi sản phẩm mới. Không sửa assertion để làm ca này xanh; giữ nguyên suite theo đề.

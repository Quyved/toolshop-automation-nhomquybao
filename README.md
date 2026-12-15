# Đồ án kiểm thử tự động Toolshop - Nhóm Quý Bảo

![CI](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/workflows/ci.yml/badge.svg)

Nhóm em xây dựng bộ kiểm thử bằng Python, Playwright và Pytest theo Page Object Model. Bộ test gồm **37 ca sau khi mở rộng dữ liệu: 22 UI, 13 API, 2 BDD**. Nhóm kiểm chứng bằng cách giữ cùng test và assertion khi chuyển từ PROD sang BUGGY; chỉ đổi cấu hình môi trường và fixture.

## Thành viên và phạm vi công việc

| Thành viên | Phần công việc theo README/lịch sử repo | PR đã merge |
|---|---|---|
| Trần Thanh Quý | Framework, Page Object, smoke, API và UI chức năng | #1, #2 |
| Cao Hoàng Phước Bảo | Network mocking, BDD, GitHub Actions, tài liệu | #3, #4, #5 |

Tên thành viên được giữ theo README gốc. Chưa có MSSV/lớp trong thông tin cung cấp. Các thay đổi bổ sung ngày 07/12/2026 có AI hỗ trợ, được chuẩn bị trên nhánh `feature/complete-project-requirements`. PR mới: [#6](https://github.com/Quyved/toolshop-automation-nhomquybao/pull/6); trạng thái CI được ghi tại docs/GITHUB_CHECK.md.

## Cài đặt

Khuyến nghị Python 3.12 cho cùng phiên bản với CI. Lượt kiểm chứng local dùng Python 3.14.2 trên Windows. Chạy trong thư mục project:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium firefox webkit
Copy-Item .env.example .env
```

Linux/macOS: dùng `python3 -m venv .venv` và `.venv/bin/python` thay cho đường dẫn Python Windows.

## Chạy kiểm thử

Lệnh PowerShell thuận tiện, nạp rõ cấu hình PROD hoặc BUGGY và tạo HTML/JUnit/trace:

```powershell
.\tools\Run-Tests.ps1 -Environment prod -Browser chromium
.\tools\Run-Tests.ps1 -Environment prod -Browser webkit
.\tools\Run-Tests.ps1 -Environment prod -Browser firefox
.\tools\Run-Tests.ps1 -Environment prod -Smoke
.\tools\Run-Tests.ps1 -Environment buggy -Browser chromium
```

`-Workers 2` là mặc định; `-Headed` để quan sát. Script nạp file ví dụ tương ứng và đặt biến môi trường cho tiến trình. Với địa chỉ Docker/custom, dùng lệnh Pytest trực tiếp và đặt BASE_URL/API_URL ở shell.

Lệnh Pytest trực tiếp (sau khi có `.env` hoặc các biến môi trường):

```powershell
.\.venv\Scripts\python.exe -m pytest --browser chromium -n 2 -v --tracing retain-on-failure --screenshot only-on-failure --html=report.html --self-contained-html
.\.venv\Scripts\python.exe -m pytest -m smoke --browser chromium -v
.\.venv\Scripts\python.exe -m pytest -m api -v
```

Để chuyển sang BUGGY bằng `.env`, thay nội dung bằng `.env.buggy.example`. Biến đã tồn tại trong shell luôn ưu tiên hơn `.env`; tránh giữ BASE_URL cũ khi đổi môi trường.

```powershell
$trace = Get-ChildItem .\test-results -Recurse -Filter trace.zip | Sort-Object LastWriteTime -Descending | Select-Object -First 1
.\.venv\Scripts\python.exe -m playwright show-trace $trace.FullName
```

## Cấu hình hai môi trường

| Biến | PROD | BUGGY |
|---|---|---|
| BASE_URL | https://practicesoftwaretesting.com | https://with-bugs.practicesoftwaretesting.com |
| API_URL | https://api.practicesoftwaretesting.com | https://api-with-bugs.practicesoftwaretesting.com |
| GITHUB_URL_PATTERN | Mẫu URL GitHub trong `.env.example` | Cùng mẫu như PROD |
| ROUTE_PREFIX | rỗng | /# |
| REGISTER_SCHEMA | modern | legacy |
| TOKEN_STORAGE | localStorage | sessionStorage |
| TOKEN_KEY | auth-token | auth-token |
| USER_MENU_TEST_ID | nav-menu | nav-user-menu |

`GITHUB_URL_PATTERN` là biểu thức chính quy kiểm tra URL tab GitHub; được nạp từ file môi trường khi chạy local và khai báo trong CI. Nếu đã có `.env` cũ, bổ sung biến này từ `.env.example`.

Không chọn môi trường bằng cách sửa assertion. Schema đăng ký, routing, storage và tên test id menu là khác biệt kỹ thuật được xử lý qua cấu hình. Suite không dùng `/carts` API vì BUGGY không có endpoint này; kiểm thử giỏ qua UI vẫn chạy ở cả hai môi trường.

## Thiết kế và tính độc lập

- `pages/`: mỗi trang/thành phần một lớp; BasePage chứa điều hướng chung. Locator là thuộc tính của Page Object, ưu tiên data-test rồi role; không có assertion trong Page Object.
- `conftest.py`: fixture session đặt test id attribute, đăng ký tài khoản nhóm, đăng nhập UI một lần và lưu storage state. Fixture function tạo context mới cho từng test. Khi chạy xdist, mỗi worker có một session/tài khoản riêng.
- `auth_state` lưu cookie/localStorage bằng storage_state; auth token ở sessionStorage được ghi riêng và khôi phục bằng init script giới hạn đúng origin. Không lưu giỏ hàng vào state dùng chung.
- Mọi thao tác ghi giỏ/liên hệ dùng tài khoản riêng. Email UUID, mật khẩu mạnh sinh ngẫu nhiên. Test sai đăng nhập dùng email không tồn tại; không sửa tài khoản mẫu. Negative test mật khẩu rò rỉ chỉ dùng email mới và cố tình yêu cầu server từ chối.
- API dùng APIRequestContext độc lập và dispose sau test. pytest-playwright 0.10 + Playwright >=1.60 ghi trace API thật cho client tạo qua playwright.request.new_context khi bật tracing. API test không cần mở trình duyệt.
- UI dùng `expect()` để chờ trạng thái; so sánh dữ liệu Python dùng `assert`/`pytest.approx`. Không dùng time.sleep. Các request và trạng thái hoàn thành giúp tránh đọc dữ liệu trước khi giao diện cập nhật.
- Các marker: smoke, regression, ui, api, bdd. regression được gắn cho toàn suite trong collection hook.

## Bảng test case

Tiền điều kiện chung: cấu hình đúng hai URL; site hoạt động và có dữ liệu seed; browser đã cài. Tài khoản nhóm được fixture tạo khi test cần xác thực. Mỗi tên test dưới đây liên kết tới file triển khai, không phải một kết quả chạy giả định.

| ID | Chức năng | Test / mô tả | Các bước | Input | Kết quả mong đợi |
|---|---|---|---|---|---|
| UI-01 | Danh sách / tìm kiếm | [`test_search_keyword_pliers_shows_matching_products`](tests/ui/test_smoke.py) | Mở trang chủ → nhập pliers → Search | pliers | Có kết quả; mọi tên chứa pliers |
| UI-02 | Giỏ hàng | [`test_cart_add_claw_hammer_quantity_three_updates_badge`](tests/ui/test_smoke.py) | Đăng nhập tài khoản nhóm → tìm Claw Hammer → thêm 3 | Claw Hammer, 3 | Thông báo thêm thành công; badge = 3 |
| UI-03 | Xác thực | [`test_login_nonexistent_email_shows_invalid_error`](tests/ui/test_smoke.py) | Mở Login → nhập email không tồn tại → Login | nobody-here@example.com | Invalid email or password; vẫn ở Login |
| UI-04 | Liên hệ | [`test_contact_empty_form_shows_required_errors`](tests/ui/test_smoke.py) | Mở Contact → gửi form trống | Trống | Báo đúng Subject is required và Message is required |
| UI-05 | Liên hệ | [`test_contact_without_subject_shows_error`](tests/ui/test_smoke.py) | Điền các ô khác, bỏ subject → Submit | Không chọn subject | Báo đúng Subject is required |
| UI-06 | Tìm kiếm | [`test_search_unknown_keyword_shows_no_results_message`](tests/ui/test_ui_functional.py) | Tìm từ khóa không có sản phẩm | zzz-no-such-tool | Có thông báo không tìm thấy; 0 thẻ sản phẩm |
| UI-07 | Sắp xếp | [`test_sort_by_price_orders_products`](tests/ui/test_ui_functional.py) | Mở catalog → chọn thứ tự giá | price,asc / price,desc | Giá đúng thứ tự; 2 bộ dữ liệu |
| UI-08 | Bộ lọc | [`test_filter_category_hammer_shows_matching_products`](tests/ui/test_ui_functional.py) | Chọn checkbox Hammer | Hammer | Có kết quả; mọi tên chứa hammer |
| UI-09 | Chi tiết | [`test_product_detail_shows_name_and_price`](tests/ui/test_ui_functional.py) | Tìm Thor Hammer → mở chi tiết | Thor Hammer | Đúng tên; giá dương |
| UI-10 | Giỏ hàng | [`test_cart_line_price_equals_unit_price_times_quantity`](tests/ui/test_ui_functional.py) | Tài khoản nhóm → thêm 2 Combination Pliers → giỏ | Combination Pliers, 2 | Thành tiền = đơn giá × 2; tổng = tổng các dòng |
| UI-11 | Điều hướng | [`test_navigation_home_from_contact_returns_catalog`](tests/ui/test_ui_functional.py) | Mở Contact → nhấn Home | Không | Quay về danh sách sản phẩm |
| UI-12 | Xác thực | [`test_login_empty_form_shows_required_errors`](tests/ui/test_ui_functional.py) | Mở Login → gửi form trống | Trống | Đúng lỗi Email is required và Password is required |
| UI-13 | Tài khoản | [`test_account_page_logged_in_shows_user_menu`](tests/ui/test_ui_functional.py) | Khôi phục storage state → mở Account | Tài khoản QA Bot của nhóm | My account; menu có đúng tên QA Bot |
| UI-14 | Route: chặn ảnh | [`test_home_without_images_still_lists_products`](tests/ui/test_network.py) | Đăng ký page.route chặn ảnh → mở catalog | Đuôi ảnh png/jpg/webp/avif/svg | Có request bị chặn; tên sản phẩm vẫn hiển thị |
| UI-15 | Route: giả lập rỗng | [`test_home_with_empty_product_list_shows_no_results`](tests/ui/test_network.py) | Mock phản hồi danh sách data=[] → mở catalog | EMPTY_PAGE | Hiện thông báo không tìm thấy; 0 sản phẩm |
| UI-16 | Route: lỗi 500 | [`test_home_when_product_api_fails_page_stays_usable`](tests/ui/test_network.py) | Mock danh sách HTTP 500 → mở catalog | HTTP 500 | Không có sản phẩm; ô tìm kiếm vẫn nhập được |
| UI-17 | Route: sửa dữ liệu | [`test_home_renders_price_from_api_response`](tests/ui/test_network.py) | Fetch phản hồi thật → thay giá đầu → fulfill | 999.99 | UI hiển thị $999.99 |
| UI-18 | Xác thực token | [`test_account_page_with_token_injected_skips_login_form`](tests/ui/test_network.py) | API login tài khoản nhóm → nạp token đúng storage → Account | Bearer token | Account mở; menu hiển thị QA Bot |
| UI-19 | Thanh trượt giá | [`test_price_slider_lower_maximum_limits_visible_prices`](tests/ui/test_required_interactions.py) | Kéo thumb tối đa sang trái → chờ API → đọc giá | Giới hạn đọc từ aria-valuenow | Giới hạn giảm; mọi giá nằm trong khoảng mới |
| UI-20 | Tải tệp | [`test_contact_upload_empty_text_file_sends_message`](tests/ui/test_required_interactions.py) | Tài khoản nhóm → Contact → chọn subject → đính kèm → gửi | empty.txt, 0 byte | Có xác nhận và request attach-file thành công |
| UI-21 | Tab mới | [`test_footer_github_link_opens_separate_tab`](tests/ui/test_required_interactions.py) | Mở catalog → click GitHub ở footer | Link có sẵn trên UI | Tab GitHub riêng mở; trang gốc vẫn nhập được |
| API-01 | Health | [`test_status_available_returns_toolshop_metadata`](tests/api/test_auth_api.py) | GET /status | Không | HTTP 200; JSON object có version kiểu chuỗi |
| API-02 | Đăng nhập | [`test_login_owned_account_returns_bearer_token`](tests/api/test_auth_api.py) | POST /users/login | Email/mật khẩu ngẫu nhiên của nhóm | 2xx; access_token không rỗng; token_type=bearer |
| API-03 | Schema sản phẩm | [`test_products_first_page_has_pagination_and_product_shape`](tests/api/test_products_api.py) | GET /products?page=1 | page=1 | Có pagination; id str/int, name str, price số dương |
| API-04 | Tìm kiếm theo JSON | [`test_search_api_returns_only_matching_names`](tests/api/test_products_api.py) | Đọc data/search_keywords.json → GET /products/search | pliers, hammer, saw, wrench | Có kết quả; mọi tên khớp từ khóa; 4 bộ dữ liệu |
| API-05 | Lỗi 4xx | [`test_protected_or_missing_resource_returns_4xx`](tests/api/test_products_api.py) | GET endpoint không quyền / không tồn tại | /users/me; /products/does-not-exist | 401 và 404; 2 bộ dữ liệu |
| API-06 | Validation đăng ký | [`test_register_empty_body_returns_422_with_field_errors`](tests/api/test_users_api.py) | POST /users/register với body rỗng | {} | 422; có lỗi email và password |
| API-07 | Chính sách mật khẩu | [`test_register_leaked_password_is_rejected`](tests/api/test_users_api.py) | Đăng ký email riêng với mật khẩu thuộc dữ liệu rò rỉ | Welcome01! (negative test) | 422; lỗi password; không dùng tài khoản mẫu |
| API-08 | Token / hồ sơ | [`test_users_me_with_token_returns_own_profile`](tests/api/test_users_api.py) | GET /users/me kèm Authorization | Bearer token của tài khoản nhóm | 200; email đúng tài khoản đã đăng ký |
| API-09 | Dữ liệu nhạy cảm | [`test_register_response_does_not_expose_password`](tests/api/test_users_api.py) | POST /users/register với dữ liệu hợp lệ mới | Email và mật khẩu ngẫu nhiên | 201; JSON không chứa key password |
| BDD-01 | Luồng tìm kiếm → giỏ | [`test_cart_calculates_line_price_and_total_for_a_searched_product`](tests/bdd/test_cart.py) | Given catalog → tìm → chi tiết → thêm → xem giỏ → kiểm tra | pliers/Combination Pliers/1; hammer/Claw Hammer/3 | Đúng tên, số lượng, thành tiền và tổng; 2 Examples |

## CI và artifact

Workflow kích hoạt khi push main, pull request, workflow_dispatch. Job PROD chạy ma trận Chromium/Firefox/WebKit trên ubuntu-latest, fail-fast=false, 2 worker, rerun tối đa 1 lần. Retry chỉ giúp nhận diện chập chờn, không thay assertion hoặc đánh dấu xanh lỗi BUGGY. Hai worker hạn chế CPU/RAM và tránh gây quá tải site; local có thể thay qua -Workers.

CI dựng Toolshop riêng bằng Docker từ cấu hình mẫu `toolshop/`, tránh Cloudflare của site công khai. Job BUGGY dùng cùng suite, image sprint5-with-bugs, continue-on-error=true. Vì vậy dấu xanh toàn workflow không có nghĩa BUGGY xanh; luôn mở job và artifact BUGGY.

Mỗi browser có artifact riêng, HTML self-contained luôn upload kể cả thất bại; lỗi UI có screenshot và trace, lỗi API có trace. Retention 7 ngày. Không commit report.html, test-results, .venv hay __pycache__. Không có yêu cầu nộp báo cáo Word/PDF riêng trong đề; sản phẩm chính là repository, README, báo cáo test và BUG_REPORT.

[CI đã xác minh - run 47836004390](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/runs/47836004390): Chromium, Firefox và WebKit đều **37 passed**; artifact upload thành công. Xem [CI_RESULTS.md](docs/CI_RESULTS.md) cho log, artifact và phân loại BUGGY Docker.

![Tóm tắt CI từ GitHub API và job logs thật](docs/screenshots/ci-summary-current.png)

Ảnh CI là bản tóm tắt dữ liệu được dựng có ghi nguồn, không phải ảnh chụp giao diện GitHub. Bằng chứng gốc là run và artifact được liên kết.

![Trace Viewer của lượt kiểm thử mới](docs/screenshots/trace-viewer-current.png)

Kết quả kiểm chứng mới được ghi tại [VALIDATION.md](docs/VALIDATION.md). Thư mục kết quả bàn giao ngoài project chứa HTML/JUnit và trace; mở HTML để xem chi tiết từng ca. Theo dõi PR và workflow của nhánh hoàn thiện tại docs/GITHUB_CHECK.md; chỉ dùng ảnh CI mới khi lượt chạy đã hoàn tất.

## Lỗi phát hiện và sự cố môi trường

Xem [BUG_REPORT.md](docs/BUG_REPORT.md) để có bước tái hiện, mong đợi/thực tế, test và bằng chứng. Một lỗi gây nhiều test fail chỉ tính một lần. Không cộng lỗi do khác route, schema địa chỉ, token storage, số lượng/id sản phẩm hoặc tính năng không có ở phiên bản cũ.

Site công khai đặt lại dữ liệu mỗi giờ theo mã nguồn Toolshop. Nếu test chạy cắt qua thời điểm reset, tài khoản session có thể bị xóa; cần kiểm tra timestamp/request và chạy lại sau reset, hoặc dùng Docker. Không bỏ assertion để né sự cố này.

## Git/GitHub

Xem [GITHUB_CHECK.md](docs/GITHUB_CHECK.md) cho bằng chứng public repo, protected main, PR và lần CI được xác minh. ZIP không chứa .git và các file runtime. Thay đổi được đưa qua nhánh/PR, giữ lịch sử main của nhóm.

Để đưa thay đổi local lên repo, mở nhánh mới trong checkout của nhóm, review diff, commit bằng tài khoản thật của người thực hiện, push nhánh và tạo PR vào main. CI mới phải chạy trước khi merge. Không tạo lịch sử commit giả để thay phần đóng góp cá nhân.

## AI hỗ trợ

README gốc ghi nhận Copilot hỗ trợ `test_contact_without_subject_shows_error`; nhóm sửa assertion thành đúng `Subject is required` (672cff5 → e4c44df).

Ngày 07/12/2026, Codex hỗ trợ đọc đề, rà repository, bổ sung slider/upload/tab mới, sửa fixture môi trường và sessionStorage, dùng tài khoản nhóm cho giỏ, sửa đồng bộ/tìm sản phẩm, trace API, chạy thử PROD/BUGGY và cập nhật tài liệu. Các nội dung này có AI hỗ trợ; commit công cụ không thay thế việc thành viên tự đọc và giải thích code. Khi vấn đáp, từng thành viên cần giải thích phần mình nhận, đặc biệt scope fixture, context isolation, locator, mock và lý do assertion bắt được lỗi.

## Tài liệu tham khảo

- Đề bài: “Yêu cầu project cuối kỳ.pdf”, 7 trang do người dùng cung cấp.
- [Playwright Pytest](https://playwright.dev/python/docs/test-runners) và [APIRequestContext tracing](https://playwright.dev/python/docs/api/class-apirequestcontext#api-request-context-tracing).
- [Pytest parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html).
- [pytest-bdd](https://pytest-bdd.readthedocs.io/en/stable/).
- [GitHub Actions artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data).
- [Toolshop Swagger](https://api.practicesoftwaretesting.com/api/documentation).
- [Mã nguồn hệ thống Toolshop](https://github.com/testsmith-io/practice-software-testing): chỉ đối chiếu hệ thống được kiểm thử; không chép test từ nhóm khác.

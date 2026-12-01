# toolshop-automation-nhomquybao

<br><br>


## Phân công công việc từng thành viên.
| Member | Công việc |
|---|---|
| Trần Thanh Quý | sprint-1 tasks PR #1 |
| Trần Thanh Quý | sprint-2 tasks PR #2 |
| Cao Hoàng Phước Bảo | sprint-2b tasks PR #3 |
| Cao Hoàng Phước Bảo | sprint-3 tasks PR #4 |

<br><br>


## Hướng dẫn cài đặt và chạy
### Chạy test PROD
1. Cấu hình env bằng terminal (hoặc copy file `.env.example` và đổi tên thành `.env` nếu chưa có file `.env`):
```powershell
$env:BASE_URL="https://practicesoftwaretesting.com"
$env:API_URL="https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX=""
```
<br>

2. Chạy test
```powershell
pytest --browser=chromium -v
```
<br>

3. Chạy test song song:
```powershell
pytest --browser=chromium -n 2 -v
```
<br>

<br><br>


### Chạy test BUGGY
1. Cấu hình env bằng terminal (hoặc copy file `.env.example` và đổi tên thành `.env` nếu chưa có file `.env`, nếu có sẵn file `.env` rồi thì uncomment các dòng dưới):
```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
```
<br>

2. Chạy test (chú ý sẽ có test fail, đây là cố ý)
```powershell
pytest --browser=chromium -v --tracing=retain-on-failure --screenshot=only-on-failure
```
<br>

3. Xem Playwright trace
```powershell
$trace = Get-ChildItem .\test-results -Recurse -Filter trace.zip Sort-Object LastWriteTime -Descending Select-Object -First 1
playwright show-trace $trace.FullName
```
<br>

<br><br>


## Bảng test case
### 1. API Testing

| Trường hợp kiểm thử | Kết quả mong đợi |
|---|---|
| Trạng thái API trả về 200 | API phản hồi thành công |
| Dữ liệu sản phẩm trả về định dạng JSON hợp lệ | Cấu trúc phản hồi hợp lệ |
| Đăng ký tài khoản không hiển thị mật khẩu | Trường mật khẩu nhạy cảm được loại bỏ |
| Người dùng không được ủy quyền | API từ chối quyền truy cập |
| Sản phẩm không tồn tại | API trả về thông báo lỗi phù hợp |
| Người dùng đã xác thực truy cập hồ sơ | Hồ sơ người dùng có thể truy cập được |
| Tìm kiếm sản phẩm – kìm | Trả về các sản phẩm phù hợp |
| Tìm kiếm sản phẩm – búa | Trả về các sản phẩm phù hợp |
| Tìm kiếm sản phẩm – cưa | Trả về các sản phẩm phù hợp |
| Tìm kiếm sản phẩm – cờ lê | Trả về các sản phẩm phù hợp |

<br>

### 2. BDD Testing

| Trường hợp kiểm thử | Kết quả mong đợi |
|---|---|
| Thêm Kìm kết hợp (Combination Pliers), số lượng 1 | Sản phẩm và số lượng trong giỏ hàng chính xác |
| Thêm Búa nhổ đinh (Claw Hammer), số lượng 2 | Sản phẩm và số lượng trong giỏ hàng chính xác |

<br>

### 3. UI Testing

| Trường hợp kiểm thử | Kết quả mong đợi |
|---|---|
| Chặn hiển thị hình ảnh sản phẩm | Thông tin sản phẩm vẫn hiển thị |
| Danh sách sản phẩm trống | Hiển thị thông báo không tìm thấy kết quả |
| Tìm kiếm kìm | Hiển thị các sản phẩm phù hợp |
| Thêm 3 chiếc búa vuốt vào giỏ hàng | Sản phẩm và số lượng trong giỏ hàng chính xác |
| Đăng nhập không hợp lệ | Hiển thị thông báo xác thực đăng nhập |
| Biểu mẫu liên hệ trống | Thông báo xác thực các trường bắt buộc hoạt động đúng |
| Tìm kiếm búa | Chỉ hiển thị các sản phẩm phù hợp |
| Chi tiết sản phẩm | Hiển thị thông tin sản phẩm chính xác |
| Thay đổi số lượng sản phẩm | Số lượng được cập nhật |
| Hiển thị giỏ hàng | Sản phẩm đã thêm được hiển thị |
| Truy cập bằng tài khoản đã xác thực | Người dùng có thể mở mục "Tài khoản của tôi" |
| Các trường trong biểu mẫu liên hệ | Tất cả các trường bắt buộc đều có sẵn |
<br>

<br><br>



## Badge CI, ảnh lượt CI xanh, ảnh Trace Viewer 
![CI](https://github.com/Quyved/toolshop-automation-nhomquybao/actions/workflows/ci.yml/badge.svg)
![CI xanh](docs/screenshots/ci-green.png)
![Trace Viewer](docs/screenshots/trace-viewer.png)
<br>

<br><br>


## Sử dụng AI
| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | Copilot | Điền các trường liên hệ khác, bỏ trống subject và kiểm tra lỗi đầu tiên có hiển thị | Chỉ kiểm tra có lỗi bất kỳ, nên lỗi sai vẫn có thể làm test xanh | Kiểm tra đúng nội dung `Subject is required` | `672cff5` → `e4c44df` |
<br>

<br><br>


## Link tới docs/BUG_REPORT.md
[BUG_REPORT.md](./docs/BUG_REPORT.md)
<br>

<br><br>
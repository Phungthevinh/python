# 🌐 BÀI 06: GIAO THỨC HTTP, THƯ VIỆN URLLIB VÀ GỌI API WEB

> **Góc nhìn người học**: Bạn hãy tưởng tượng internet giống như **một nhà hàng sang trọng**:
> - Bạn là thực khách ngồi ở bàn (Client).
> - Đầu bếp nấu nướng bên trong bếp là máy chủ (Server).
> - Để gọi món, bạn không được tự ý chạy vào bếp, mà phải thông qua **người phục vụ bưng bê chuyển thực đơn** ➔ Đó chính là **giao thức HTTP**!
> - Tấm phiếu gọi món ghi rõ: Tôi muốn **LẤY** đồ ăn (Phương thức `GET`), tôi muốn **GỬI THÊM** món mới (Phương thức `POST`), hoặc **HỦY** món (Phương thức `DELETE`). Kết quả đầu bếp trả về sẽ có mã trạng thái: `200 OK` (Món đã nấu xong), `404 Not Found` (Món này nhà hàng không bán), hoặc `500 Server Error` (Bếp bị cháy)!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Học HTTP / API?

Mọi ứng dụng hiện đại đều không thể sống cô lập:
- Ứng dụng xem thời tiết cần gọi API OpenWeather để lấy nhiệt độ.
- Ứng dụng bán hàng cần gọi API ngân hàng để kiểm tra tiền về.
- Bot trí tuệ nhân tạo cần gửi câu hỏi lên OpenAI API hoặc Gemini API và nhận câu trả lời dạng JSON.

Thư viện chuẩn `urllib` có sẵn trong mọi bản cài đặt Python mà không cần cài thêm bất kỳ gói nào, rất thích hợp khi chạy các script nhẹ hoặc trong môi trường máy chủ bị hạn chế kết nối internet bên ngoài.

---

## 2. Bảng Tóm Tắt Mã Trạng Thái HTTP & Phương Thức Phổ Biến

### 4 Phương thức HTTP kinh điển:
| Phương thức | Ý nghĩa hành động | Dữ liệu kèm theo |
| :--- | :--- | :--- |
| **GET** | Xin lấy dữ liệu về để xem (Đọc tin tức, lấy danh sách sản phẩm) | Tham số gắn trên URL (`?trang=2&id=5`) |
| **POST** | Gửi dữ liệu mới lên máy chủ (Đăng ký tài khoản, gửi đơn hàng) | Gửi qua thân tin nhắn (Body) dạng JSON |
| **PUT / PATCH** | Cập nhật / Sửa đổi thông tin đã có | Dữ liệu mới gửi trong Body |
| **DELETE** | Xóa bỏ một tài nguyên trên máy chủ | Thường chỉ cần ID tài nguyên |

### 5 Nhóm mã trạng thái HTTP (Status Code):
| Đầu số | Ý nghĩa | Ví dụ kinh điển |
| :--- | :--- | :--- |
| **2xx** | Thành công (Success) | `200 OK`, `201 Created` (Tạo mới thành công) |
| **3xx** | Chuyển hướng (Redirection) | `301 Moved Permanently`, `302 Found` |
| **4xx** | Lỗi do phía Client gửi sai (Client Error) | `400 Bad Request` (Dữ liệu sai), `401 Unauthorized` (Chưa đăng nhập), `404 Not Found` (Không tìm thấy) |
| **5xx** | Lỗi sập do phía Server (Server Error) | `500 Internal Server Error`, `503 Service Unavailable` |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập (có sẵn máy chủ HTTP giả lập chạy offline) nằm tại `06_http_urllib_va_goi_api.py`.

### 3.1. Gọi API GET bằng `urllib.request` và giải mã JSON
```python
import urllib.request
import json

url = "https://api.github.com/zen"
# Thêm Header User-Agent để máy chủ không chặn
yeu_cau = urllib.request.Request(
    url,
    headers={"User-Agent": "UngDungPython/1.0"}
)

try:
    with urllib.request.urlopen(yeu_cau, timeout=5) as phan_hoi:
        ma_trang_thai = phan_hoi.status # 200
        noi_dung_raw = phan_hoi.read().decode("utf-8")
        print("Mã trạng thái:", ma_trang_thai)
        print("Thông điệp:", noi_dung_raw)
except urllib.error.URLError as e:
    print("Lỗi kết nối:", e)
```

### 3.2. Bước tiếp theo trong thực tế: Chuyển sang `requests` hoặc `httpx`
Mặc dù `urllib` có sẵn, nhưng trong các dự án công ty thực tế, lập trình viên thường dùng thư viện bên ngoài là **`requests`** hoặc **`httpx`** (hỗ trợ Asyncio) vì cú pháp trực quan gấp 10 lần:
```python
# Cài đặt: pip install requests
import requests

# Gọi GET cực ngắn gọn
res = requests.get("https://api.example.com/users", params={"page": 1})
data = res.json() # Tự động phân tích JSON!

# Gọi POST kèm JSON
res_post = requests.post("https://api.example.com/users", json={"name": "An", "age": 25})
print("Mã phản hồi:", res_post.status_code)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên giải mã `.decode('utf-8')` khi xử lý chuỗi văn bản & quên đóng `HTTPError`
- Khi đọc từ `phan_hoi.read()`, dữ liệu nhận về là **`bytes`** (từ Python 3.6+, `json.loads()` có thể nhận trực tiếp `bytes`, nhưng nếu bạn cần in, tách chuỗi hay chạy Regex thì bắt buộc phải `.decode("utf-8")` sang `str`).
- Khi bắt `except urllib.error.HTTPError as loi:`, đối tượng `loi` cũng là một file-like response đang mở — hãy dùng `with loi:` trước khi đọc `loi.read()` để tránh `ResourceWarning` rò rỉ tài nguyên!

> [!NOTE]
> Từ **Python 3.14+**, `urllib.request` đã bổ sung hỗ trợ **SHA-256 Digest Authentication** (RFC 7616) giúp xác thực HTTP an toàn hơn so với MD5 cũ. File `06_http_urllib_va_goi_api.py` tự dựng server `http.server` tại `127.0.0.1` để bạn thử đầy đủ GET / POST / DELETE / 404 hoàn toàn offline.

### ⚠️ Bẫy 2: Không đặt `timeout`
Nếu bạn viết `urllib.request.urlopen(url)` mà không truyền `timeout=...`, khi máy chủ đích bị treo mạng, chương trình Python của bạn sẽ bị **đơ vĩnh viễn không bao giờ kết thúc**! Luôn luôn đặt giới hạn thời gian chờ, ví dụ `timeout=10`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Mã hóa tham số URL tiếng Việt bằng `urllib.parse`
Viết hàm tạo đường dẫn tìm kiếm Google từ từ khóa tiếng Việt:
Ví dụ từ khóa: `"học lập trình python 3.15"`.
Sử dụng `urllib.parse.urlencode` để tạo ra chuỗi tìm kiếm an toàn: `"https://www.google.com/search?q=h%E1%BB%8Dc+l%E1%BA%ADp+tr%C3%ACnh+python+3.15"`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import urllib.parse

def tao_link_tim_kiem(tu_khoa: str) -> str:
    goc = "https://www.google.com/search"
    tham_so = {"q": tu_khoa}
    chuoi_query = urllib.parse.urlencode(tham_so)
    return f"{goc}?{chuoi_query}"

link = tao_link_tim_kiem("học lập trình python 3.15")
print(link)
```
</details>

---

### 📝 Bài tập 2: Tải file ảnh từ Internet về lưu vào đĩa
Viết hàm `tai_anh(url: str, ten_file_dich: str)` sử dụng `urllib.request.urlopen` đọc từng khối dữ liệu nhị phân (chunks) và ghi vào tệp ảnh trên máy.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import urllib.request

def tai_file(url: str, ten_file: str):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as response, open(ten_file, "wb") as f:
        # Đọc theo từng khối 8KB để tránh tốn RAM nếu file lớn
        while True:
            khoi = response.read(8192)
            if not khoi:
                break
            f.write(khoi)
    print(f"✅ Đã tải file về thành công: {ten_file}")

# tai_file("https://httpbin.org/image/png", "anh_test.png")
```
</details>

---

### 📝 Bài tập 3: Xử lý ngoại lệ HTTPError và lấy nội dung lỗi từ máy chủ
Khi máy chủ trả về mã lỗi `404` hoặc `500`, `urllib` sẽ ném ngoại lệ `urllib.error.HTTPError`. Hãy viết khối `try/except` bắt đúng lỗi này và in mã trạng thái kèm thông điệp giải thích.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import urllib.request
import urllib.error

url_loi = "https://httpbin.org/status/404"

try:
    with urllib.request.urlopen(url_loi, timeout=5) as resp:
        print("Thành công:", resp.status)
except urllib.error.HTTPError as e:
    print(f"❌ Máy chủ trả về lỗi HTTP: {e.code} - {e.reason}")
except urllib.error.URLError as e:
    print(f"❌ Không thể kết nối tới máy chủ: {e.reason}")
```
</details>


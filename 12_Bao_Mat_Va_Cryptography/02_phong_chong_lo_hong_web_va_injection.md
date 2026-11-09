# 📘 BÀI 02: PHÒNG CHỐNG CODE INJECTION VÀ TẤN CÔNG DUYỆT THƯ MỤC

---

## 💡 1. Tại Sao Hàm `eval()` Lại Được Gọi Là "Hiểm Họa Chết Người"?

Nhiều người mới học khi muốn chuyển một chuỗi chữ dạng `"{'a': 1}"` thành Dictionary thường dùng hàm **`eval()`**:
```python
# ❌ TUYỆT ĐỐI KHÔNG DÙNG:
du_lieu = eval(chuoi_nguoi_dung_gui_len)
```
**Tại sao eval() lại cực kỳ nguy hiểm?**
- Hàm `eval()` sẽ **thực thi bất kỳ dòng lệnh Python nào** được truyền vào!
- Kẻ xấu chỉ cần gửi lên đoạn mã: `__import__('os').system('rmdir /s /q C:\\')` hoặc mã tải virus về máy chủ.
- Chương trình của bạn sẽ **ngây thơ chạy lệnh đó** và toàn bộ dữ liệu trên máy tính sẽ bị xóa sạch!

### ✅ Giải pháp cứu cánh: `ast.literal_eval()`
Thư viện `ast` có sẵn hàm `ast.literal_eval()`:
- Nó chỉ phân tích các cấu trúc dữ liệu thuần túy (số, chữ, list, tuple, dict).
- Nếu kẻ xấu cố tình chèn hàm thực thi mã độc, `ast.literal_eval()` sẽ lập tức **ném ra lỗi và chặn đứng cuộc tấn công**!

---

## 🚪 2. Tấn Công Duyệt Thư Mục (Path Traversal) Là Gì?

Khi bạn cho phép người dùng tải file bằng tên file:
```python
ten_file = input("Nhập tên file cần xem: ")
with open(f"/var/www/uploads/{ten_file}") as f:
    return f.read()
```
Hacker sẽ nhập vào: **`../../../../etc/passwd`** hoặc **`../../Windows/System32/config/SAM`** để thoát ra khỏi thư mục uploads và đọc trộm các file chứa mật khẩu bí mật của hệ điều hành!

### ✅ Cách phòng vệ chuẩn xác:
Luôn dùng **`pathlib.Path.resolve()`** kết hợp với **`.is_relative_to()`** để kiểm tra xem file có thực sự nằm trong ranh giới thư mục cho phép hay không.

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_phong_chong_lo_hong_web_va_injection.py
import ast

chuoi_an_toan = "[1, 2, 3, 'Python']"
chuoi_nguy_hiem = "__import__('os').system('calc.exe')"

print("--- INPUT ---: Phân tích 2 chuỗi dữ liệu với ast.literal_eval()")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
# 1. Phân tích chuỗi an toàn
data = ast.literal_eval(chuoi_an_toan)
print(f"  * Dữ liệu an toàn được chuyển đổi: {data}")

# 2. Ngăn chặn chuỗi độc hại
try:
    ast.literal_eval(chuoi_nguy_hiem)
except ValueError:
    print("  🚨 ĐÃ CHẶN ĐỨNG: Phát hiện mã độc cố tình kích hoạt qua eval!")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Phân tích 2 chuỗi dữ liệu với ast.literal_eval()

--- OUTPUT ---:
  * Dữ liệu an toàn được chuyển đổi: [1, 2, 3, 'Python']
  🚨 ĐÃ CHẶN ĐỨNG: Phát hiện mã độc cố tình kích hoạt qua eval!
```


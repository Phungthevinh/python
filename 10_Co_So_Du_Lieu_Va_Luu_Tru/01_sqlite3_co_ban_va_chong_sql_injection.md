# 📘 BÀI 01: CƠ SỞ DỮ LIỆU SQLITE3 VÀ PHÒNG CHỐNG TẤN CÔNG SQL INJECTION

---

## 💡 1. SQLite3 Là Gì? (Cơ Sở Dữ Liệu Nằm Gọn Trong 1 Tệp Tin)

Khi ứng dụng của bạn có hàng triệu người dùng, việc lưu trữ vào file văn bản `.txt` hay `.json` sẽ trở nên rất chậm. Bạn cần một **Cơ sở dữ liệu quan hệ (Relational Database)**:
- Thư viện **`sqlite3`** được **tích hợp sẵn 100% trong Python** (không cần cài đặt MySQL, PostgreSQL hay máy chủ phức tạp nào cả).
- Toàn bộ cơ sở dữ liệu của bạn được đóng gói gọn gàng trong **đúng 1 tệp tin duy nhất** (ví dụ `dulieu.db`) trên ổ đĩa.

---

## 🛑 2. Lỗ Hổng Nguy Hiểm Nhất Thế Giới: SQL Injection

Hãy tưởng tượng bạn viết code đăng nhập bằng cách ghép chuỗi F-String:
```python
# ❌ CODE NGUY HIỂM CHẾT NGƯỜI (SQL INJECTION):
cau_lenh = f"SELECT * FROM users WHERE username = '{ten_dang_nhap}'"
```
Kẻ xấu chỉ cần gõ tên đăng nhập là: `' OR '1'='1`  
Câu lệnh sẽ biến thành: `WHERE username = '' OR '1'='1'` (luôn luôn Đúng!), và **hacker có thể đăng nhập vào tài khoản của bất kỳ ai mà không cần mật khẩu**!

### ✅ Cách viết an toàn tuyệt đối: Dùng dấu hỏi chấm `?` (Parameterized Query)
```python
# Python và SQLite sẽ tự động vô hiệu hóa mọi ký tự nguy hiểm:
cursor.execute("SELECT * FROM users WHERE username = ?", (ten_dang_nhap,))
```

---

## 💳 3. Giao Dịch (Transaction): Commit và Rollback

Hãy tưởng tượng bạn chuyển 1 triệu đồng cho bạn của mình:
1. Trừ 1 triệu trong tài khoản của bạn.
2. Cộng 1 triệu vào tài khoản bạn của bạn.

Nếu đang làm bước 1 xong thì đột ngột mất điện:
- Nếu không có **Transaction**: Bạn bị mất 1 triệu mà bạn kia chưa nhận được!
- Với **Transaction**: Khi có lỗi, hệ thống sẽ tự động kích hoạt **`Rollback` (Hủy bỏ mọi thay đổi dở dang)**, tiền sẽ quay trở lại tài khoản của bạn an toàn 100%!

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_sqlite3_co_ban_va_chong_sql_injection.py
import sqlite3
import tempfile
from pathlib import Path

db_file = Path(tempfile.gettempdir()) / "ngan_hang.db"

with sqlite3.connect(db_file) as conn:
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS tk (ten TEXT, so_du REAL)")
    cursor.execute("DELETE FROM tk") # Xóa dữ liệu cũ
    cursor.execute("INSERT INTO tk VALUES (?, ?)", ("Alice", 1000.0))
    cursor.execute("INSERT INTO tk VALUES (?, ?)", ("Bob", 200.0))
    conn.commit()


# --- INPUT ---
print("--- INPUT ---: Tài khoản ban đầu:")
print("  * Alice: 1,000 USD")
print("  * Bob  : 200 USD")

# Chuyển 300 USD từ Alice sang Bob
with sqlite3.connect(db_file) as conn:
    cursor = conn.cursor()
    cursor.execute("UPDATE tk SET so_du = so_du - 300 WHERE ten = 'Alice'")
    cursor.execute("UPDATE tk SET so_du = so_du + 300 WHERE ten = 'Bob'")
    conn.commit()

# --- OUTPUT ---
print("\n--- OUTPUT ---: Sau khi chuyển khoản thành công:")
with sqlite3.connect(db_file) as conn:
    for ten, so_du in conn.execute("SELECT * FROM tk"):
        print(f"  * {ten}: {so_du:.0f} USD")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Tài khoản ban đầu:
  * Alice: 1,000 USD
  * Bob  : 200 USD

--- OUTPUT ---: Sau khi chuyển khoản thành công:
  * Alice: 700 USD
  * Bob  : 500 USD
```


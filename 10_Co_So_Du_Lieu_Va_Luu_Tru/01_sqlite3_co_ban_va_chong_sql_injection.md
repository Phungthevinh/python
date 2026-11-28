# 📘 BÀI 01: CƠ SỞ DỮ LIỆU SQLITE3 VÀ PHÒNG CHỐNG TẤN CÔNG SQL INJECTION

---

## 💡 1. SQLite3 Là Gì? (Cơ Sở Dữ Liệu Nằm Gọn Trong 1 Tệp Tin)

Khi ứng dụng của bạn lưu trữ hàng chục ngàn đến hàng triệu bản ghi, việc đọc ghi vào file văn bản thô `.txt` hay `.json` sẽ trở nên vô cùng chậm chạp và dễ bị hỏng dữ liệu khi nhiều tiến trình cùng truy cập. Bạn cần một **Cơ sở dữ liệu quan hệ (Relational Database)**:

> 🧠 **Ẩn dụ đời thực:** Hãy tưởng tượng SQLite3 như một **chiếc két sắt thông minh bỏ túi**:
> - Các hệ quản trị như MySQL hay PostgreSQL giống như **một tòa ngân hàng đồ sộ**: Bạn phải xin giấy phép, thuê bảo vệ, mở cổng mạng, cài đặt phần mềm máy chủ cồng kềnh.
> - Còn **`sqlite3`** giống như **chiếc két mini di động đi kèm phòng bạn**: Nó được **tích hợp sẵn 100% trong Python** (không cần cài thêm bất kỳ phần mềm hay thiết lập server nào). Toàn bộ bảng biểu, dữ liệu của bạn nằm gọn trong **đúng 1 file duy nhất** (ví dụ `ngan_hang.db`) trên ổ cứng máy tính!

---

## 🛠️ 2. Cú Pháp & Bảng So Sánh Kỹ Thuật

### 2.1. Bảng so sánh Cách Viết Nguy Hiểm vs Cách Viết Chuẩn An Toàn

| Tiêu chí | ❌ Ghép chuỗi F-String (Cực kỳ nguy hiểm) | ✅ Parameterized Query `?` (Chuẩn an toàn) |
| :--- | :--- | :--- |
| **Cú pháp** | `f"SELECT * FROM users WHERE user = '{name}'"` | `"SELECT * FROM users WHERE user = ?", (name,)` |
| **Bảo vệ** | Không có (kẻ xấu chèn mã SQL vào chạy trực tiếp) | Engine SQLite tự động bọc dữ liệu, biến mã độc thành chuỗi thô |
| **Hiệu năng** | SQLite phải biên dịch lại câu lệnh mỗi lần chạy | SQLite tái sử dụng Execution Plan đã biên dịch (nhanh hơn) |

### 2.2. Giao Dịch (Transaction): Commit và Rollback
Giao dịch đảm bảo nguyên lý **Tất cả hoặc Không gì cả (All or Nothing)**:
- **`conn.commit()`**: Xác nhận lưu vĩnh viễn tất cả thay đổi vào tệp cơ sở dữ liệu.
- **`conn.rollback()`**: Hủy bỏ toàn bộ các bước đã làm nếu có bất kỳ một lỗi nào xảy ra ở giữa, khôi phục trạng thái nguyên vẹn ban đầu.
- **`sqlite3.Row`**: Mặc định SQLite trả về Tuple `(1, 'Alice', 1000)`. Khi bật `conn.row_factory = sqlite3.Row`, bạn có thể truy xuất theo tên cột như Dictionary: `row["username"]` hoặc `row["so_du"]`.

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn trong file [01_sqlite3_co_ban_va_chong_sql_injection.py](01_sqlite3_co_ban_va_chong_sql_injection.py):

```python
from contextlib import closing
import sqlite3
import tempfile
from pathlib import Path

db_file = Path(tempfile.gettempdir()) / "test_bank.db"

# 1. Khởi tạo bảng với ràng buộc kiểu dữ liệu
# Lưu ý: closing(...) đảm bảo ĐÓNG kết nối; khối `, conn:` tự động commit/rollback transaction
with closing(sqlite3.connect(db_file)) as conn, conn:
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nguoi_dung (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            so_du REAL DEFAULT 0.0
        )
    """)

# 2. Thêm người dùng an toàn bằng Parameterized Query
def them_nguoi_dung(username: str, email: str, so_du: float):
    with closing(sqlite3.connect(db_file)) as conn, conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO nguoi_dung (username, email, so_du) VALUES (?, ?, ?)",
            (username, email, so_du)
        )

# 3. Giao dịch chuyển khoản an toàn (Có kiểm tra số tiền dương & Rollback)
def chuyen_khoan(nguoi_gui: str, nguoi_nhan: str, so_tien: float) -> bool:
    if so_tien <= 0:
        print("  ❌ Giao dịch thất bại: Số tiền chuyển phải lớn hơn 0!")
        return False

    with closing(sqlite3.connect(db_file)) as conn:
        try:
            cursor = conn.cursor()
            # Bước 1: Trừ tiền người gửi
            cursor.execute(
                "UPDATE nguoi_dung SET so_du = so_du - ? WHERE username = ? AND so_du >= ?",
                (so_tien, nguoi_gui, so_tien)
            )
            if cursor.rowcount == 0:
                raise ValueError("Không đủ số dư hoặc tài khoản không tồn tại!")
            
            # Bước 2: Cộng tiền người nhận
            cursor.execute(
                "UPDATE nguoi_dung SET so_du = so_du + ? WHERE username = ?",
                (so_tien, nguoi_nhan)
            )
            if cursor.rowcount == 0:
                raise ValueError("Tài khoản người nhận không tồn tại!")

            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            print(f"  ❌ Giao dịch thất bại: {e}. Đã Rollback an toàn!")
            return False
```

### Chạy file thực thi:
```bash
python 10_Co_So_Du_Lieu_Va_Luu_Tru/01_sqlite3_co_ban_va_chong_sql_injection.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 10_01: CƠ SỞ DỮ LIỆU SQLITE3 VÀ PHÒNG CHỐNG SQL INJECTION
======================================================================

--- 1. THÊM NGƯỜI DÙNG AN TOÀN (PARAMETERIZED QUERIES) ---
--- INPUT ---: Thêm 2 tài khoản: 'alice' (1,000,000 VND) và 'bob' (200,000 VND)
--- OUTPUT ---:
  * Alice: {'id': 1, 'username': 'alice', 'email': 'alice@example.com', 'so_du': 1000000.0}
  * Bob  : {'id': 2, 'username': 'bob', 'email': 'bob@example.com', 'so_du': 200000.0}

--- 2. THỰC HIỆN GIAO DỊCH CHUYỂN TIỀN (TRANSACTION SUCCESS) ---
--- INPUT ---: Alice chuyển cho Bob 300,000 VND
--- OUTPUT ---:
  * Kết quả chuyển: Thành công
  * Alice sau chuyển: 700,000 VND
  * Bob sau nhận    : 500,000 VND

--- 3. TRANSACTION ROLLBACK KHI SỐ DƯ KHÔNG ĐỦ ---
--- INPUT ---: Alice cố chuyển cho Bob 5,000,000 VND (Số dư hiện chỉ còn 700k)
--- OUTPUT ---:
  ❌ Giao dịch thất bại: Tài khoản 'alice' không đủ số dư hoặc không tồn tại!. Đã Rollback an toàn!
  * Số dư Alice không bị thay đổi: 700,000 VND

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên dấu phẩy khi truyền Tuple có đúng 1 tham số
```python
# ❌ LỖI KINH ĐIỂN: Python hiểu ("alice") là kiểu chuỗi str chứ không phải tuple!
cursor.execute("SELECT * FROM nguoi_dung WHERE username = ?", ("alice"))
# Báo lỗi: ValueError hoặc TypeError: parameters are of unsupported type

# ✅ CÁCH SỬA ĐÚNG: Luôn có dấu phẩy ở cuối để tạo 1-tuple
cursor.execute("SELECT * FROM nguoi_dung WHERE username = ?", ("alice",))
```

### ⚠️ Bẫy 2: Quên gọi `conn.commit()` sau lệnh INSERT / UPDATE
Nếu không gọi `conn.commit()`, dữ liệu vừa thêm chỉ tồn tại trong bộ nhớ tạm thời của tiến trình đó. Khi tắt chương trình, cơ sở dữ liệu sẽ trống trơn và không lưu lại bất cứ thứ gì!

### ⚠️ Bẫy 3: Hiểu nhầm `with sqlite3.connect(...) as conn:` tự đóng kết nối & lỗi `database is locked`
Một hiểu lầm cực kỳ phổ biến trong Python là nghĩ `with sqlite3.connect(...) as conn:` sẽ tự động đóng file `.db`. **Thực tế KHÔNG PHẢI VẬY!** Context manager của `sqlite3.Connection` **chỉ tự động `commit()` hoặc `rollback()` transaction**, còn kết nối vẫn mở (gây `ResourceWarning: unclosed database` và dễ dẫn đến `sqlite3.OperationalError: database is locked`).  
**Cách khắc phục chuẩn:**
- Kết hợp `contextlib.closing` để đóng kết nối chắc chắn: `with closing(sqlite3.connect(db_path)) as conn, conn:`
- Bật chế độ ghi song song WAL nếu có nhiều tiến trình đọc/ghi: `conn.execute("PRAGMA journal_mode=WAL;")`

> [!NOTE]
> **Lưu ý thực tế & Python 3.14 / 3.15:**
> - **Tiền tệ trong thực tế:** Ví dụ dùng `REAL` cho đơn giản, nhưng trong hệ thống tài chính thực tế hãy lưu tiền bằng `INTEGER` (đơn vị nhỏ nhất như đồng/xu) hoặc `TEXT` kết hợp `decimal.Decimal` để tránh sai số dấu phẩy động.
> - **Cập nhật Python 3.14+:** `sqlite3.version` và `sqlite3.version_info` đã bị xóa (hãy dùng `sqlite3.sqlite_version`). Khi dùng named placeholder (`:username`), bắt buộc truyền `dict` (truyền `list`/`tuple` sẽ báo lỗi).

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Tìm kiếm tài khoản an toàn với toán tử `LIKE`
Hãy viết hàm `tim_kiem_theo_email(db_path: Path, duoi_email: str) -> list[str]` tìm kiếm tất cả người dùng có email chứa phần đuôi chỉ định (ví dụ `"@example.com"`). Đảm bảo không bị dính SQL Injection.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
from contextlib import closing

def tim_kiem_theo_email(db_path: Path, duoi_email: str) -> list[str]:
    with closing(sqlite3.connect(db_path)) as conn:
        cursor = conn.cursor()
        # Chú ý: Dấu % ký tự đại diện phải nằm trong giá trị tham số, KHÔNG ghép vào chuỗi SQL!
        mau_tim = f"%{duoi_email}%"
        cursor.execute("SELECT username FROM nguoi_dung WHERE email LIKE ?", (mau_tim,))
        return [row[0] for row in cursor.fetchall()]

# Chạy thử:
ket_qua = tim_kiem_theo_email(db_file, "example.com")
print(f"Người dùng khớp: {ket_qua}")  # In ra: ['alice', 'bob']
```
</details>

---

### 📌 Bài tập 2: Tính tổng tài sản hệ thống bằng hàm tổng hợp SQL
Hãy viết hàm `tinh_tong_tien_trong_ngan_hang(db_path: Path) -> float` sử dụng câu lệnh `SELECT SUM(so_du) FROM nguoi_dung`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
from contextlib import closing

def tinh_tong_tien_trong_ngan_hang(db_path: Path) -> float:
    with closing(sqlite3.connect(db_path)) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COALESCE(SUM(so_du), 0.0) FROM nguoi_dung")
        tong = cursor.fetchone()[0]
        return float(tong)

# Chạy thử:
tong = tinh_tong_tien_trong_ngan_hang(db_file)
print(f"Tổng tài sản hệ thống: {tong:,.0f} VND")
```
</details>

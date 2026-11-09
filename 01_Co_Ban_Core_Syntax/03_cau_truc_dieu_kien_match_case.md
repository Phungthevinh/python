# 📘 BÀI 03: RẼ NHÁNH ĐIỀU KIỆN VÀ TOÀN TẬP STRUCTURAL PATTERN MATCHING (MATCH - CASE)

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ làm chủ một trong những tính năng mạnh mẽ nhất của Python hiện đại:
1. **Câu lệnh điều kiện `if - elif - else` và biểu thức 3 ngôi (Ternary Expression)**.
2. **Quy tắc thụt lề (Indentation) và các lỗi cú pháp kinh điển**.
3. **Làm chủ 5 kiểu so khớp mẫu trong Cấu trúc `match ... case` (PEP 634):**
   - So khớp giá trị trực tiếp (Literal Patterns).
   - So khớp chuỗi tuần tự (Sequence Patterns: `[cmd, x, y]` và `[cmd, *rest]`).
   - So khớp từ điển (Mapping Patterns: `{"role": "admin", ...}`).
   - So khớp điều kiện bảo vệ (Guards: `case ... if condition`).
   - So khớp đối tượng lớp (Class Patterns: `case Lenh(action="STOP")`).

---

## 🔀 1. Cấu Trúc Điều Kiện `if - elif - else` & Toán Tử 3 Ngôi

### 1.1. Cấu trúc chuẩn
```python
diem = 8.5

if diem >= 9.0:
    xep_loai = "Xuất sắc"
elif diem >= 8.0:
    xep_loai = "Giỏi"
elif diem >= 5.0:
    xep_loai = "Đạt"
else:
    xep_loai = "Chưa đạt"
```

### 1.2. Biểu thức 3 ngôi (Ternary Operator) - Viết if/else trên 1 dòng
Khi bạn chỉ muốn gán giá trị cho một biến tùy theo điều kiện:
```python
# Cú pháp: <giá_trị_nếu_đúng> if <điều_kiện> else <giá_trị_nếu_sai>
trang_thai = "Đạt" if diem >= 5.0 else "Trượt"
```
Cách viết này cực kỳ gọn gàng, súc tích và mang đậm phong cách Pythonic!

---

## 🎯 2. Structural Pattern Matching (`match ... case`) Là Gì?

Trước Python 3.10, nếu bạn nhận được một gói dữ liệu (Data Packet) phức tạp từ mạng và cần bóc tách kiểm tra, bạn phải viết hàng chục dòng `if isinstance(...) and ... and ...` rất rối rắm.  
Từ **Python 3.10 trở đi và tối ưu vượt bậc trên Python 3.15**, cú pháp **`match ... case`** giống như một **máy quét tia X thông minh**, vừa kiểm tra kiểu dáng vừa tự động bóc tách các biến bên trong ra cùng một lúc!

---

## 🧩 3. Mổ Xẻ 5 Dạng So Khớp Mẫu Của `match ... case`

### Dạng 1: So khớp giá trị đơn thuần (Literal Pattern)
```python
match lenh:
    case "PING":
        return "PONG: Máy chủ sẵn sàng!"
```

### Dạng 2: So khớp chuỗi danh sách tuần tự (Sequence Pattern)
Có thể bóc tách trực tiếp phần tử thứ nhất, thứ hai, hoặc dùng dấu sao `*rest` để thu gom phần còn lại:
```python
match goi_tin:
    # Khớp nếu là danh sách có đúng 3 phần tử: phần tử đầu là "MOVE", 2 phần tử sau gán vào x và y
    case ["MOVE", x, y]:
        return f"Di chuyển robot tới tọa độ ({x}, {y})"

    # Khớp nếu phần tử đầu là "BROADCAST", toàn bộ các phần tử phía sau gom vào tin_nhan
    case ["BROADCAST", *tin_nhan]:
        return f"Phát sóng thông điệp: {' '.join(tin_nhan)}"
```

### Dạng 3: So khớp Từ điển (Mapping Pattern)
Tự động kiểm tra các khóa (keys) bên trong Dictionary:
```python
match user_data:
    # Khớp nếu dictionary có khóa "role" là "admin", và tự trích xuất giá trị "user"
    case {"loai": "auth", "user": ten_user, "role": "admin"}:
        return f"Đăng nhập Admin: {ten_user} (Toàn quyền)"
```

### Dạng 4: So khớp kèm điều kiện bảo vệ (Guards: `if`)
Chỉ khi mẫu khớp VÀ điều kiện `if` đúng thì khối `case` mới được chạy:
```python
match user_data:
    case {"loai": "auth", "user": ten_user} if ten_user != "":
        return f"Người dùng thông thường: {ten_user}"
```

### Dạng 5: So khớp Đối tượng Lớp (Class Pattern)
Kiểm tra xem đối tượng có thuộc Class cụ thể hay không và bóc tách trực tiếp các thuộc tính của đối tượng đó:
```python
from dataclasses import dataclass

@dataclass
class LenhDieuKhien:
    hanh_dong: str
    toa_do: tuple[int, int]
    uu_tien: bool = False

match cmd:
    case LenhDieuKhien(hanh_dong="STOP", uu_tien=True):
        return "CẢNH BÁO: DỪNG KHẨN CẤP TOÀN BỘ HỆ THỐNG!"
        
    case LenhDieuKhien(hanh_dong=action, toa_do=(x, y)):
        return f"Thực hiện '{action}' tại vị trí ({x}, {y})"

    # Dấu gạch dưới _ là trường hợp mặc định (Wildcard) khi không khớp bất kỳ trường hợp nào ở trên
    case _:
        return "Gói lệnh không hợp lệ!"
```

---

## 📥📤 4. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 03_cau_truc_dieu_kien_match_case.py
from dataclasses import dataclass

@dataclass
class LenhDieuKhien:
    hanh_dong: str
    toa_do: tuple[int, int]
    uu_tien: bool = False


def xu_ly_goi_tin(goi_tin: dict | list | LenhDieuKhien | str) -> str:
    match goi_tin:
        case "PING":
            return "PONG: Máy chủ phản hồi tốt!"

        case ["MOVE", x, y]:
            return f"Di chuyển robot tới tọa độ ({x}, {y})"

        case ["BROADCAST", *tin_nhan]:
            return f"Phát sóng thông báo: {' '.join(tin_nhan)}"

        case {"loai": "auth", "user": ten, "role": "admin"}:
            return f"Đăng nhập Quản trị viên: {ten} (Full quyền)"

        case {"loai": "auth", "user": ten} if ten != "":
            return f"Đăng nhập Người dùng thường: {ten}"

        case LenhDieuKhien(hanh_dong="STOP", uu_tien=True):
            return "🚨 CẢNH BÁO: DỪNG KHẨN CẤP HỆ THỐNG!"

        case LenhDieuKhien(hanh_dong=action, toa_do=(x, y)):
            return f"Thực thi lệnh '{action}' tại ({x}, {y})"

        case _:
            return f"Gói tin không nhận dạng được: {goi_tin}"


# --- THỰC THI KIỂM THỬ ĐẦU VÀO VÀ ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO STRUCTURAL PATTERN MATCHING (MATCH - CASE)")
    print("=" * 70)

    tap_test = [
        "PING",
        ["MOVE", 120, 350],
        ["BROADCAST", "Hệ", "thống", "bảo", "trì"],
        {"loai": "auth", "user": "admin_root", "role": "admin"},
        LenhDieuKhien(hanh_dong="STOP", toa_do=(0, 0), uu_tien=True),
        (999, "UNKNOWN")
    ]

    for idx, test_input in enumerate(tap_test, start=1):
        print(f"\n[Test Case {idx}]")
        print(f"--- INPUT --- : {test_input}")
        output = xu_ly_goi_tin(test_input)
        print(f"--- OUTPUT ---: {output}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

# 📘 BÀI 03: RẼ NHÁNH ĐIỀU KIỆN VÀ TOÀN TẬP STRUCTURAL PATTERN MATCHING (MATCH - CASE)

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Cần Rẽ Nhánh?

### Ẩn dụ đời thực: Ngã ba đường, Đèn tín hiệu giao thông & Máy quét hành lý sân bay
- **Câu lệnh `if - elif - else`**: Giống như khi bạn lái xe đến một **ngã ba đường có đèn tín hiệu giao thông**:
  - *Nếu* đèn xanh: Đi tiếp (`if den == "xanh"`).
  - *Ngược lại, nếu* đèn vàng: Đi chậm lại (`elif den == "vang"`).
  - *Còn lại (đèn đỏ)*: Dừng xe ngay lập tức (`else`).
  Mỗi thời điểm, bạn chỉ có thể chọn rẽ vào **đúng một làn đường duy nhất**!
- **Cấu trúc `match ... case` (Structural Pattern Matching)**: Giống như một chiếc **máy quét an ninh tia X tự động ở sân bay**:
  - Máy quét nhìn xuyên qua kiện hành lý của hành khách: nếu là kiện hàng chứa `["MOVE", x, y]`, máy chuyển tới băng chuyền robot; nếu là kiện hàng có nhãn `{"loai": "auth", "role": "admin"}`, máy tự động bóc tách tên người dùng và mở cửa ưu tiên! Vừa kiểm tra hình dạng (Pattern) vừa tự động rút trích dữ liệu ra ngoài cực kỳ thanh lịch.

---

## 🔀 2. Bảng Cú Pháp Điều Kiện `if - elif - else` & 5 Dạng `match - case`

### 2.1. Cấu trúc `if - elif - else` và Biểu thức ba ngôi (Ternary Operator):
```python
diem = 8.5

# Cấu trúc rẽ nhánh kinh điển
if diem >= 9.0:
    xep_loai = "Xuất sắc"
elif diem >= 8.0:
    xep_loai = "Giỏi"
elif diem >= 5.0:
    xep_loai = "Đạt"
else:
    xep_loai = "Chưa đạt"

# Toán tử ba ngôi trên 1 dòng: <kết_quả_khi_đúng> if <điều_kiện> else <kết_quả_khi_sai>
trang_thai = "Đỗ" if diem >= 5.0 else "Trượt"
```

#### Khi nào khối lệnh trong `if` được thực thi?
- **Điều kiện đúng (Truthy)**: Python đánh giá biểu thức sau `if` qua `bool(<biểu_thức>)`. Nếu kết quả là `True` (hoặc thuộc nhóm **Truthy**), khối lệnh bên trong `if` sẽ chạy.
  - **Truthy (Được chạy)**: Phép so sánh/logic đúng (`diem >= 5`, `a != b`), số khác `0` (`1`, `-5`, `0.5`), chuỗi không rỗng (`"An"`, `" "`), collection có phần tử (`[1]`, `{"k": "v"}`).
  - **Falsy (Bị bỏ qua)**: `False`, `None`, số `0`, `0.0`, chuỗi rỗng `""`, và các collection rỗng (`[]`, `()`, `{}`, `set()`).
- **Thứ tự kiểm tra `if - elif - else`**: Python kiểm tra từ **trên xuống dưới**. Nhánh **đầu tiên** có điều kiện Truthy sẽ được thực thi, sau đó Python **bỏ qua toàn bộ các nhánh còn lại** (kể cả khi điều kiện bên dưới cũng đúng). Nhánh `else` chỉ chạy khi mọi `if` và `elif` phía trên đều Falsy.

```python
ten = "An"
if ten:          # "An" không rỗng (Truthy) -> CHẠY
    print("Xin chào", ten)

so_luong = 0
if so_luong:     # 0 là Falsy -> BỎ QUA
    print("Còn hàng")
```

### 2.2. Kết hợp nhiều điều kiện trong `if - elif` với `and`, `or`, `not`, `in` và `all()` / `any()`:
Khi điều kiện thực tế có nhiều tiêu chí, ta kết hợp chúng bằng toán tử logic (lưu ý thứ tự ưu tiên `not` ➔ `and` ➔ `or`, nên dùng `()` để rõ nghĩa):
```python
tuoi = 20
co_ve = True
la_vip = False
vai_tro = "mod"

# 1. Kết hợp and / or / not kèm ngoặc tròn ()
if (tuoi >= 18 and co_ve) or la_vip:
    print("Được phép vào rạp!")

if not la_vip and tuoi < 22:
    print("Áp dụng vé ưu đãi sinh viên.")

# 2. Dùng 'in' thay cho chuỗi 'or' dài dòng
# Thay vì: if vai_tro == "admin" or vai_tro == "mod" or vai_tro == "editor":
if vai_tro in ("admin", "mod", "editor"):
    print("Có quyền quản trị!")

# 3. Dùng all() / any() khi có nhiều điều kiện độc lập
if all([tuoi >= 18, co_ve, vai_tro != "banned"]):
    print("Đủ tất cả điều kiện!")
```

### 2.3. Bảng 5 dạng so khớp trong `match ... case` (Python 3.10 - 3.15):

| Dạng khớp | Cú pháp mẫu | Mô tả hành vi |
| :--- | :--- | :--- |
| **1. Khớp giá trị (Literal & OR `\|`)** | `case "PING":`<br>`case "A1" \| "A2":` | Khớp chính xác giá trị cụ thể (dùng `\|` để khớp nhiều mẫu tương tự `or`) |
| **2. Khớp chuỗi (Sequence)** | `case ["MOVE", x, y]:`<br>`case ["LOG", *rest]:` | Khớp danh sách/tuple và tự động bóc tách các phần tử |
| **3. Khớp từ điển (Mapping)** | `case {"role": "admin", "user": ten}:` | Khớp cấu trúc Dictionary và trích xuất giá trị theo khóa |
| **4. Khớp có điều kiện bảo vệ (Guards)** | `case x if x > 0 and x % 2 == 0:` | Chỉ khớp khi thỏa mãn thêm điều kiện `if` (có thể kết hợp `and`, `or`, `not`) |
| **5. Khớp lớp đối tượng (Class Pattern)** | `case Lenh(action="STOP"):` | Khớp thể hiện của Class và bóc tách thuộc tính |
| **Mặc định (Wildcard)** | `case _:` | Nhánh cuối cùng khớp với mọi trường hợp còn lại |

---

## 📥📤 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn hoàn chỉnh nằm trong tệp `03_cau_truc_dieu_kien_match_case.py`.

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


# --- KIỂM THỬ ĐẦU VÀO VÀ ĐẦU RA ---
test_1 = ["MOVE", 100, 200]
test_2 = {"loai": "auth", "user": "admin_root", "role": "admin"}
test_3 = LenhDieuKhien("STOP", (0, 0), uu_tien=True)

print("--- INPUT 1 ---:", test_1)
print("--- OUTPUT 1 ---:", xu_ly_goi_tin(test_1))

print("\n--- INPUT 2 ---:", test_2)
print("--- OUTPUT 2 ---:", xu_ly_goi_tin(test_2))

print("\n--- INPUT 3 ---:", test_3)
print("--- OUTPUT 3 ---:", xu_ly_goi_tin(test_3))
```

### Kết quả hiển thị:
```text
--- INPUT 1 ---: ['MOVE', 100, 200]
--- OUTPUT 1 ---: Di chuyển robot tới tọa độ (100, 200)

--- INPUT 2 ---: {'loai': 'auth', 'user': 'admin_root', 'role': 'admin'}
--- OUTPUT 2 ---: Đăng nhập Quản trị viên: admin_root (Full quyền)

--- INPUT 3 ---: LenhDieuKhien(hanh_dong='STOP', toa_do=(0, 0), uu_tien=True)
--- OUTPUT 3 ---: 🚨 CẢNH BÁO: DỪNG KHẨN CẤP HỆ THỐNG!
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Thường Gặp

> [!CAUTION]
> **Cạm bẫy 1: Lỗi thụt lề (IndentationError) và quên dấu hai chấm `:`**
> Python không dùng `{}` để đóng mở khối mã lệnh mà **dùng thụt lề 4 dấu cách (Spaces)**.
> ```python
> if diem >= 5:
> print("Đỗ")  # ❌ IndentationError: expected an indented block!
> 
> # Cách sửa đúng: Thụt vào 4 dấu cách
> if diem >= 5:
>     print("Đỗ")  # ✅ Đúng
> ```

> [!WARNING]
> **Cạm bẫy 2: Dùng toán tử so sánh `==` trong câu lệnh `case`**
> ```python
> # ❌ LỖI CÚ PHÁP:
> match x:
>     case == 10:  # SyntaxError: invalid syntax!
> 
> # ✅ CÁCH SỬA ĐÚNG: Ghi trực tiếp giá trị
> match x:
>     case 10:
>         print("x bằng 10")
> ```

> [!NOTE]
> **Cạm bẫy 3: Đặt tên biến trong `case` làm "bắt" nhầm mọi giá trị (Variable Capture)**
> Nếu bạn định nghĩa một hằng số `ADMIN = "admin"` ở ngoài, rồi viết:
> ```python
> match role:
>     case ADMIN:  # ⚠️ BẪY: Python hiểu 'ADMIN' ở đây là TÊN BIẾN MỚI để hứng giá trị, chứ KHÔNG PHẢI so sánh với hằng số ADMIN ở ngoài! Nhánh này sẽ khớp với MỌI role!
> ```
> **Cách sửa đúng:** Nếu muốn so sánh với biến/hằng số bên ngoài, hãy dùng dấu chấm `TenLop.HANG_SO` hoặc dùng điều kiện Guard:
> ```python
> match role:
>     case r if r == ADMIN:
>         print("Đúng là Admin!")
> ```

> [!WARNING]
> **Cạm bẫy 4: Viết sai điều kiện gộp `if role == "admin" or "mod":`**
> ```python
> role = "guest"
> # ❌ SAI: ("guest" == "admin") or ("mod") -> False or "mod" -> "mod" (Truthy -> luôn vào nhánh if!)
> if role == "admin" or "mod":
>     print("Chào quản trị viên!")
>
> # ✅ ĐÚNG: Lặp lại biến so sánh hoặc dùng toán tử 'in'
> if role == "admin" or role == "mod":
>     print("Chào quản trị viên!")
> if role in ("admin", "mod"):
>     print("Chào quản trị viên!")
> ```

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Đề bài:
Một máy bán nước tự động nhận mã phím người dùng bấm:
- Nếu bấm `"A1"`: Trả về `"Nước khoáng Lavie - 10k"`
- Nếu bấm `"B2"`: Trả về `"Trà ô long không đường - 15k"`
- Nếu bấm `"C3"`: Trả về `"Cà phê sữa đá - 20k"`
- Bất kỳ mã nào khác: Trả về `"Mã sản phẩm không hợp lệ!"`

Yêu cầu: Hãy dùng cấu trúc `match ... case` để viết hàm `lay_do_uong(ma: str) -> str`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
def lay_do_uong(ma: str) -> str:
    match ma.strip().upper():
        case "A1":
            return "Nước khoáng Lavie - 10k"
        case "B2":
            return "Trà ô long không đường - 15k"
        case "C3":
            return "Cà phê sữa đá - 20k"
        case _:
            return "Mã sản phẩm không hợp lệ!"

# Kiểm thử:
print("A1 ->", lay_do_uong("a1"))   # Nước khoáng Lavie - 10k
print("B2 ->", lay_do_uong("B2"))   # Trà ô long không đường - 15k
print("X9 ->", lay_do_uong("X9"))   # Mã sản phẩm không hợp lệ!
```
</details>

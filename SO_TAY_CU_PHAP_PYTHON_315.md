# 📖 SỔ TAY BỎ TÚI CÚ PHÁP PYTHON 3.15+ (CHEAT SHEET TOÀN TẬP)
> Tài liệu tra cứu nhanh toàn bộ cú pháp, toán tử, cấu trúc dữ liệu, các tính năng mới Python 3.12–3.15 và mẹo sửa lỗi kinh điển trong Python hiện đại.

---

## 📌 1. Các Kiểu Dữ Liệu & Ép Kiểu (Type Casting)

```python
# Kiểu nguyên thủy
x: int = 42                       # Số nguyên
pi: float = 3.14159               # Số thực
ten: str = "Python 3.15"          # Chuỗi ký tự
hop_le: bool = True               # Boolean: True hoặc False
rong: None = None                 # Giá trị rỗng

# Ép kiểu an toàn
int("123")         # -> 123
float("3.14")      # -> 3.14
str(100)           # -> "100"
bool(1)            # -> True (0, "", [], None đều thành False)
```

---

## 📌 2. Chuỗi F-String (PEP 701) & Template String `t-string` (PEP 750)

```python
gia = 1500000
ty_le = 0.8526

# Định dạng số có dấu phẩy ngăn cách hàng nghìn và làm tròn thập phân
print(f"Tổng tiền: {gia:,.0f} VND")     # -> 1,500,000 VND
print(f"Tỷ lệ    : {ty_le:.2%}")        # -> 85.26%

# Python 3.12+ (PEP 701): Dùng nháy kép lồng nhau và biểu thức phức tạp thoải mái!
ds = ["cam", "táo", "xoài"]
print(f"Danh sách: {", ".join([f"#{item.upper()}" for item in ds])}")
```

### Template Strings `t"..."` (Python 3.14+, PEP 750):
```python
from string.templatelib import Template

# Khác f-string (trả về str ngay), t-string trả về đối tượng Template
# tách rời phần chuỗi tĩnh (.strings) và giá trị nội suy (.values) -> chống XSS / SQL Injection!
user_input = "<script>alert(1)</script>"
tpl: Template = t"<p>Bình luận: {user_input}</p>"

print(tpl.strings)  # ('<p>Bình luận: ', '</p>')
print(tpl.values)   # ('<script>alert(1)</script>',)
```

---

## 📌 3. Bảng Phép Toán & Toán Tử Thường Gặp

| Phép toán | Ký hiệu | Ví dụ | Ý nghĩa |
| :--- | :---: | :---: | :--- |
| **Chia thực** | `/` | `7 / 2 = 3.5` | Luôn trả về số thực `float` |
| **Chia nguyên sàn** | `//` | `7 // 2 = 3` | Bỏ phần thập phân, lấy phần nguyên |
| **Chia lấy dư** | `%` | `7 % 2 = 1` | Tìm số dư (rất hay dùng kiểm tra chẵn/lẻ) |
| **Lũy thừa** | `**` | `2 ** 3 = 8` | $2^3 = 8$ |
| **Walrus** | `:=` | `if (n := len(ds)) > 5:` | Vừa gán giá trị vừa kiểm tra điều kiện |
| **So sánh giá trị** | `==`, `!=` | `a == b` | Hai vật có cùng nội dung hay không |
| **So sánh vùng nhớ**| `is`, `is not` | `a is None` | Hai vật có cùng là một ô nhớ RAM duy nhất |
| **Logic kết hợp** | `and`, `or`, `not` | `a > 0 and b > 0` | Kết hợp/đảo ngược điều kiện (ngắn mạch, trả về toán hạng với `and`/`or`) |
| **Thành viên** | `in`, `not in` | `x in ("A", "B")` | Kiểm tra phần tử có nằm trong tập hợp/chuỗi không |
| **Gộp điều kiện** | `all()`, `any()` | `all([dk1, dk2])` | `all`: tất cả đều đúng; `any`: ít nhất 1 cái đúng |

---

## 📌 4. Cắt Lát Mảng (Slicing Cheatsheet)

```text
Cú pháp: ds[start : stop : step] (Lấy từ start đến sát stop)
```
```python
ds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

ds[2:5]     # [2, 3, 4]      (Lấy từ vị trí 2 đến 4)
ds[:3]      # [0, 1, 2]      (Lấy 3 phần tử đầu tiên)
ds[7:]      # [7, 8, 9]      (Lấy từ vị trí 7 đến hết)
ds[-1]      # 9              (Lấy phần tử cuối cùng)
ds[::2]     # [0, 2, 4, 6, 8] (Nhảy cóc bước 2)
ds[::-1]    # [9, 8, ..., 0] (ĐẢO NGƯỢC DANH SÁCH!)
```

---

## 📌 5. Cấu Trúc Dữ Liệu Cốt Lõi (Collections)

### List (Danh sách - Có thể sửa đổi):
```python
ds = ["cam", "táo"]
ds.append("xoài")       # Thêm vào cuối (O(1))
ds.insert(0, "chuối")   # Chèn vào đầu (O(n) - Chậm)
da_xoa = ds.pop()       # Lấy phần tử cuối ra
ds.remove("táo")        # Xóa phần tử theo giá trị
gop_phang = ["ổi", *ds] # Giải nén ds ra cùng cấp (PEP 448), tránh tạo list lồng nhau
```

### Tuple (Bộ - Không thể sửa đổi):
```python
toa_do = (10, 20)
x, y = toa_do           # Unpacking cơ bản
dau, *giua, cuoi = (1, 2, 3, 4, 5) # Extended Unpacking: giua = [2, 3, 4]
```

### Dictionary & `frozendict` (Từ điển tra cứu chớp nhoáng $O(1)$):
```python
d = {"ten": "An", "tuoi": 20}
d["tuoi"] = 21                       # Sửa giá trị
val = d.get("email", "chua_co")      # Đọc an toàn, tránh KeyError!
d_moi = d | {"thanh_pho": "Hà Nội"}  # Hợp nhất 2 từ điển (PEP 584)

# Python 3.15+ (PEP 814): frozendict - Từ điển bất biến, hashable (dùng làm key dict/set)
cau_hinh = frozendict(host="localhost", port=8080)
```

### Set (Tập hợp - Tự lọc trùng lặp):
```python
s1 = {1, 2, 3}
s2 = {3, 4, 5}
giao = s1 & s2          # {3} (Phần chung)
hop  = s1 | s2          # {1, 2, 3, 4, 5} (Tất cả)
hieu = s1 - s2          # {1, 2} (Chỉ có ở s1)
```

---

## 📌 6. Comprehensions (Viết Code 1 Dòng) & Unpacking (PEP 798)

```python
# List Comprehension: Lọc số chẵn và bình phương
chan_binh_phuong = [x**2 for x in range(10) if x % 2 == 0]

# Dict Comprehension: Tên in hoa -> Độ dài tên
do_dai = {ten.upper(): len(ten) for ten in ["an", "binh", "chi"]}

# Set Comprehension: Tập hợp các phần dư chia cho 3
tap_du = {x % 3 for x in range(10)}

# Python 3.15+ (PEP 798): Unpacking * và ** ngay trong Comprehension!
ma_tran = [[1, 2], [3, 4], [5]]
lam_phang = [*hang for hang in ma_tran]              # -> [1, 2, 3, 4, 5]
gop_dict = {**d for d in [{"a": 1}, {"b": 2}]}       # -> {"a": 1, "b": 2}
```

---

## 📌 7. Cấu Trúc Rẽ Nhánh & Pattern Matching

### Biểu thức 3 ngôi:
```python
trang_thai = "Đậu" if diem >= 5.0 else "Trượt"
```

### Match - Case (Python 3.10+):
```python
match lenh:
    case "PING":
        print("PONG")
    case ["MOVE", x, y]:
        print(f"Di chuyển tới ({x}, {y})")
    case {"role": "admin", "user": ten}:
        print(f"Chào Admin {ten}")
    case _ if diem < 0:
        print("Lỗi số âm")
    case _:
        print("Mặc định khi không khớp")
```

---

## 📌 8. Hướng Đối Tượng (OOP), Hàm Khởi Tạo `__init__` & Dataclass

### Cấu trúc lớp chuẩn và hàm khởi tạo `__init__`:
```python
class Nguoi:
    # Hàm khởi tạo (Constructor): Tự động chạy khi gọi Nguoi("An", 20)
    # self đại diện cho chính đối tượng cụ thể đang được tạo
    def __init__(self, ten: str, tuoi: int = 18):
        self.ten = ten    # Thuộc tính riêng của đối tượng
        self.tuoi = tuoi

    def chao(self) -> str:
        return f"Xin chào, tôi là {self.ten}, {self.tuoi} tuổi."

p1 = Nguoi("An", 20)  # Kích hoạt __init__ ngầm định
print(p1.chao())      # "Xin chào, tôi là An, 20 tuổi."
```

### Dataclass (Tự động sinh `__init__`, tối ưu RAM với `slots=True` & bất biến `frozen=True`):
```python
from dataclasses import dataclass

# order=True: hỗ trợ so sánh/sắp xếp; frozen=True: bất biến; slots=True: tiết kiệm RAM
@dataclass(order=True, frozen=True, slots=True)
class SanPham:
    gia: float
    ten: str

sp1 = SanPham(100.0, "Bàn phím")
sp2 = SanPham(50.0, "Chuột")
print(sorted([sp1, sp2]))  # Tự động xếp: Chuột (50.0) trước, Bàn phím (100.0) sau!
```

---

## 📌 9. Ngoại Lệ, Lệnh `raise`, `ExceptionGroup` & Quản Lý Tài Nguyên

### Bắt lỗi đầy đủ chu trình:
```python
try:
    so = 10 / mau_so
except ZeroDivisionError as e:
    print(f"Bắt lỗi chia cho 0: {e}")
else:
    print("Chạy khi KHÔNG có lỗi")
finally:
    print("LUÔN LUÔN CHẠY DÙ CÓ LỖI HAY KHÔNG")
```

### Chủ động ném lỗi với `raise` & Nhóm ngoại lệ `except*` (Python 3.11+):
```python
# 1. Ném ngoại lệ có sẵn khi kiểm tra dữ liệu:
if tuoi < 0:
    raise ValueError("Tuổi không thể là số âm!")

# 2. Tự định nghĩa Exception riêng cho dự án:
class SoDuKhongDuError(Exception):
    pass

if so_rut > so_du:
    raise SoDuKhongDuError("Số dư không đủ để rút tiền!")

# 3. Re-raising & Exception Chaining:
try:
    xu_ly_du_lieu()
except ValueError as err:
    raise RuntimeError("Xử lý thất bại") from err   # Giữ nguyên nhân gốc (hoặc `from None` để ẩn)

# 4. Bắt nhiều ngoại lệ đồng thời (thường gặp trong asyncio.TaskGroup):
try:
    raise ExceptionGroup("Lỗi song song", [ValueError("Sai số"), KeyError("Thiếu khóa")])
except* ValueError as eg:
    print("Nhóm ValueError:", eg.exceptions)
except* KeyError as eg:
    print("Nhóm KeyError:", eg.exceptions)
```

### Quản lý tài nguyên an toàn (`with`) & PEP 686 (UTF-8 mặc định ở Python 3.15+):
```python
# Từ Python 3.15 (PEP 686), UTF-8 là bảng mã mặc định toàn cục (kể cả trên Windows).
# Tuy nhiên vẫn nên ghi rõ encoding="utf-8" để tương thích ngược với Python 3.12–3.14.
with open("tep.txt", "w", encoding="utf-8") as f:
    f.write("Xin chào!")  # Tự động đóng file an toàn 100% dù có lỗi nổ ra
```

---

## 📌 10. Cú Pháp & Công Cụ Mới Của Python 3.12–3.15

### Type Alias & Generic hiện đại (Python 3.12+, PEP 695):
```python
type DiemSo = tuple[str, float]

def lay_phan_tu_dau[T](ds: list[T]) -> T:
    return ds[0]
```

### Deferred Annotations & `annotationlib` (Python 3.14+, PEP 649 / 749):
```python
import annotationlib

def chao(ten: str) -> str:
    return f"Xin chào {ten}"

# Đọc chú thích kiểu dưới dạng chuỗi mà không cần đánh giá sớm (tránh lỗi forward reference)
print(annotationlib.get_annotations(chao, format=annotationlib.Format.STRING))
# -> {'ten': 'str', 'return': 'str'}
```

### Explicit Lazy Imports (Python 3.15+, PEP 810):
```python
# Chỉ thực sự tải module nặng khi lần đầu truy cập -> tăng tốc khởi động CLI
lazy import json

def xuat_json(du_lieu: dict) -> str:
    return json.dumps(du_lieu, ensure_ascii=False)
```

### Tachyon Sampling Profiler tích hợp sẵn (Python 3.15+, PEP 799):
```bash
# Đo hiệu năng CPU với chi phí cực thấp ngay từ dòng lệnh:
python -m profiling.sampling run chuong_trinh.py
```

---

## 📌 11. Top 8 Lỗi Lập Trình Phổ Biến & Cách Sửa

| Tên lỗi (Error) | Nguyên nhân gây ra | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **`IndentationError`** | Thụt đầu dòng không đều (lẫn lộn phím Tab và phím Space). | Dùng thống nhất 4 dấu cách (Space) cho mọi khối lệnh. |
| **`TypeError: unsupported operand`** | Cố tình cộng một số nguyên với một chuỗi chữ (`10 + "5"`). | Ép kiểu chuỗi thành số: `10 + int("5")`. |
| **`ValueError`** | Kiểu dữ liệu đúng nhưng giá trị không hợp lệ (`int("abc")`). | Bọc trong `try...except ValueError:` hoặc kiểm tra trước khi ép kiểu. |
| **`AttributeError`** | Gọi phương thức/thuộc tính không tồn tại trên đối tượng (ví dụ `None.strip()`). | Kiểm tra `if obj is not None:` và xem lại kiểu dữ liệu thực tế của biến. |
| **`IndexError: list index out of range`** | Gọi vị trí `ds[5]` trong khi danh sách chỉ có 3 phần tử. | Kiểm tra `len(ds)` trước khi truy cập chỉ số. |
| **`KeyError`** | Đọc một khóa không hề có trong Dictionary bằng ngoặc vuông `d["sdt"]`. | Dùng phương thức an toàn: `d.get("sdt", None)`. |
| **`ZeroDivisionError`** | Thực hiện phép chia cho số 0 (`10 / 0`). | Dùng câu lệnh `if mau_so != 0:` trước khi chia. |
| **`NameError: name 'x' is not defined`** | Dùng biến `x` trước khi gán giá trị cho nó, hoặc gõ sai chính tả tên biến. | Kiểm tra lại dòng gán biến hoặc chính tả chữ hoa/thường. |

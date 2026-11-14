# 📖 SỔ TAY BỎ TÚI CÚ PHÁP PYTHON 3.15+ (CHEAT SHEET TOÀN TẬP)
> Tài liệu tra cứu nhanh toàn bộ cú pháp, toán tử, cấu trúc dữ liệu, các hàm thông dụng và mẹo sửa lỗi kinh điển trong Python hiện đại.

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

## 📌 2. Kỹ Thuật Định Dạng Chuỗi F-String (PEP 701)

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
ds[::2]     # [0, 2, 4, 6, 8](Nhảy cóc bước 2)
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
```

### Tuple (Bộ - Không thể sửa đổi):
```python
toa_do = (10, 20)
x, y = toa_do           # Unpacking cơ bản
dau, *giua, cuoi = (1, 2, 3, 4, 5) # Extended Unpacking: giua = [2, 3, 4]
```

### Dictionary (Từ điển tra cứu chớp nhoáng $O(1)$):
```python
d = {"ten": "An", "tuoi": 20}
d["tuoi"] = 21                       # Sửa giá trị
val = d.get("email", "chua_co")      # Đọc an toàn, tránh KeyError!
d_moi = d | {"thanh_pho": "Hà Nội"}  # Hợp nhất 2 từ điển (PEP 584)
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

## 📌 6. Comprehensions (Viết Code 1 Dòng)

```python
# List Comprehension: Lọc số chẵn và bình phương
chan_binh_phuong = [x**2 for x in range(10) if x % 2 == 0]

# Dict Comprehension: Tên in hoa -> Độ dài tên
do_dai = {ten.upper(): len(ten) for ten in ["an", "binh", "chi"]}

# Set Comprehension: Tập hợp các phần dư chia cho 3
tap_du = {x % 3 for x in range(10)}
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

### Dataclass (Tự động sinh `__init__` không cần viết tay):
```python
from dataclasses import dataclass

# Dataclass tự động sinh __init__, __repr__, __eq__, và sắp xếp
@dataclass(order=True)
class SanPham:
    gia: float
    ten: str

sp1 = SanPham(100.0, "Bàn phím")  # Đã có sẵn __init__ tự động!
sp2 = SanPham(50.0, "Chuột")
print(sorted([sp1, sp2]))  # Tự động xếp: Chuột (50.0) trước, Bàn phím (100.0) sau!
```

---

## 📌 9. Ngoại Lệ, Lệnh `raise` & Quản Lý Tài Nguyên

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

### Chủ động ném lỗi với `raise`:
```python
# 1. Ném ngoại lệ có sẵn khi kiểm tra dữ liệu:
if tuoi < 0:
    raise ValueError("Tuổi không thể là số âm!")

# 2. Tự định nghĩa Exception riêng cho dự án:
class SoDuKhongDuError(Exception):
    pass

if so_rut > so_du:
    raise SoDuKhongDuError("Số dư không đủ để rút tiền!")

# 3. Re-raising (Bắt lỗi ghi log rồi ném tiếp lên tầng trên):
try:
    xu_ly_du_lieu()
except ValueError:
    ghi_log_loi()
    raise  # Ném tiếp chính xác lỗi đó lên tầng giao diện

# 4. Exception Chaining (Nối chuỗi lỗi hoặc ẩn vết lỗi nội bộ):
raise APIError("Lỗi gọi dịch vụ") from loi_mang        # Giữ lại nguyên nhân gốc
raise APIError("Lỗi bảo mật") from None               # Xóa sạch traceback nội bộ
```

### Quản lý tài nguyên an toàn (`with`):
```python
with open("tep.txt", "w", encoding="utf-8") as f:
    f.write("Xin chào!")  # Tự động đóng file an toàn 100% dù có lỗi nổ ra
```

---

## 📌 10. Top 6 Lỗi Lập Trình Phổ Biến & Cách Sửa

| Tên lỗi (Error) | Nguyên nhân gây ra | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **`IndentationError`** | Thụt đầu dòng không đều (lẫn lộn phím Tab và phím Space). | Dùng thống nhất 4 dấu cách (Space) cho mọi khối lệnh. |
| **`TypeError: unsupported operand`** | Cố tình cộng một số nguyên với một chuỗi chữ (`10 + "5"`). | Ép kiểu chuỗi thành số: `10 + int("5")`. |
| **`IndexError: list index out of range`** | Gọi vị trí `ds[5]` trong khi danh sách chỉ có 3 phần tử. | Kiểm tra `len(ds)` trước khi truy cập chỉ số. |
| **`KeyError`** | Đọc một khóa không hề có trong Dictionary bằng ngoặc vuông `d["sdt"]`. | Dùng phương thức an toàn: `d.get("sdt", None)`. |
| **`ZeroDivisionError`** | Thực hiện phép chia cho số 0 (`10 / 0`). | Dùng câu lệnh `if mau_so != 0:` trước khi chia. |
| **`NameError: name 'x' is not defined`** | Dùng biến `x` trước khi gán giá trị cho nó, hoặc gõ sai chính tả tên biến. | Kiểm tra lại dòng gán biến hoặc chính tả chữ hoa/thường. |


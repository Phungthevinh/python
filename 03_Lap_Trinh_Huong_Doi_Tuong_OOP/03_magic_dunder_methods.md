# 📘 BÀI 03: PHƯƠNG THỨC MA THUẬT (MAGIC / DUNDER METHODS) TOÀN TẬP

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong Python, bạn có bao giờ thắc mắc:
- *Tại sao khi gọi `len([1, 2, 3])` thì Python biết độ dài danh sách?*
- *Tại sao dấu cộng `+` vừa cộng được 2 số nguyên, vừa nối được 2 chuỗi chữ, và làm sao để dấu `+` cộng được 2 đối tượng do chính bạn tạo ra?*
- *Làm sao để một đối tượng tự tạo có thể dùng được cú pháp ngoặc vuông `obj[0]` hoặc từ khóa `in` giống như một List hay Dictionary?*

Tất cả câu trả lời đều nằm ở **Dunder Methods (Magic Methods)**!

---

## 💡 1. Dunder Method Là Gì? (Hệ Thống Phím Tắt Của Python)

Từ **"Dunder"** là viết tắt của **Double Underscore** (hai dấu gạch dưới `__` ở đầu và cuối).  
Ví dụ: `__init__`, `__str__`, `__repr__`, `__add__`, `__getitem__`.

> [!NOTE]
> **Bản chất của Dunder Methods:**  
> Python là ngôn ngữ hướng đối tượng hoàn toàn. Mỗi toán tử hay hàm dựng sẵn (`+`, `-`, `*`, `==`, `len()`, `str()`) thực chất chỉ là một **"phím tắt cú pháp"** trỏ tới một Dunder Method tương ứng bên trong class!

```text
[Bạn gõ trên code]                   [Python âm thầm dịch thành]
   len(gio_hang)         =======>      gio_hang.__len__()
   v1 + v2               =======>      v1.__add__(v2)
   v1 * 3                =======>      v1.__mul__(3)
   "Màn hình" in gio     =======>      gio.__contains__("Màn hình")
   gio[1]                =======>      gio.__getitem__(1)
   gio("GIAM50K")        =======>      gio.__call__("GIAM50K")
```

---

## 🎩 2. Mổ Xẻ Các Nhóm Dunder Methods Quan Trọng Nhất

### Nhóm 1: Hiển thị chuỗi (`__str__` vs `__repr__`) - So Sánh Toàn Diện
Đây là câu hỏi phỏng vấn kinh điển: `__str__` khác gì `__repr__`?

| Tiêu chí | `__str__` (String for Humans) | `__repr__` (Representation for Developers) |
| :--- | :--- | :--- |
| **Đối tượng hướng tới** | Người dùng cuối (End-user) | Lập trình viên (Developer, Debugger, Logger) |
| **Mục đích** | Đọc dễ chịu, ngắn gọn, thân thiện | Chính xác 100%, không mập mờ kiểu dữ liệu |
| **Khi nào được gọi?** | `print(obj)`, `str(obj)`, `f"{obj}"` | Nhập biến vào Python REPL, `repr(obj)`, `f"{obj!r}"`, nhật ký lỗi (logging) |
| **Hành vi trong Collection** | **KHÔNG ĐƯỢC DÙNG** khi in bên trong List/Dict! | **LUÔN LUÔN ĐƯỢC DÙNG** khi in List/Dict: `print([obj])` |
| **Quy ước lý tưởng** | Chuỗi giới thiệu tự nhiên: `"An (25 tuổi)"` | Đoạn code Python hợp lệ có thể chạy lại: `Nguoi(ten='An', tuoi=25)` sao cho `eval(repr(obj)) == obj` |

#### ⚠️ Cạm bẫy 1: Tại sao in một List lại hiển thị `<Nguoi object at 0x...>` dù đã viết `__str__`?
Khi bạn in một danh sách các đối tượng `print([p1, p2])`, Python **không gọi `__str__` của từng phần tử**, mà gọi **`__repr__`**!
Nếu bạn chỉ viết `__str__` mà quên viết `__repr__`, danh sách của bạn sẽ biến thành một đống địa chỉ RAM khó hiểu:
```python
class NguoiChiCoStr:
    def __init__(self, ten): self.ten = ten
    def __str__(self): return self.ten

ds = [NguoiChiCoStr("An"), NguoiChiCoStr("Bình")]
print(ds)  # ❌ In ra: [<__main__.NguoiChiCoStr object at 0x...>, <__main__.NguoiChiCoStr object at 0x...>]
```

#### 💡 Cơ chế Fallback (Dự phòng ngầm):
- Nếu bạn **chỉ viết `__repr__`**: Python sẽ tự động dùng `__repr__` cho cả hai trường hợp (khi gọi `str(obj)` lẫn `repr(obj)`).
- Nhưng nếu bạn **chỉ viết `__str__`**: Python **KHÔNG BAO GIỜ** dùng ngược lại cho `__repr__`.
- 👉 **Quy tắc vàng của chuyên gia**: Luôn luôn viết `__repr__` đầu tiên! Nếu cần giao diện thân thiện cho người dùng, hãy viết thêm `__str__`.

```python
class Nguoi:
    def __init__(self, ten: str, tuoi: int):
        self.ten = ten
        self.tuoi = tuoi

    # Cho người dùng cuối
    def __str__(self) -> str:
        return f"{self.ten} ({self.tuoi} tuổi)"

    # Cho lập trình viên và in trong List/Dict
    def __repr__(self) -> str:
        return f"Nguoi(ten='{self.ten}', tuoi={self.tuoi})"

p = Nguoi("Hoàng", 25)
print(str(p))     # In ra: Hoàng (25 tuổi)
print(repr(p))    # In ra: Nguoi(ten='Hoàng', tuoi=25)
print([p])        # In ra: [Nguoi(ten='Hoàng', tuoi=25)] (Gọi __repr__ sạch đẹp!)
```

---

### Nhóm 2: Nạp chồng toán tử so sánh & `@functools.total_ordering`
Trong Python, để so sánh hai đối tượng với nhau:
- `__eq__`: Bằng nhau (`==`)
- `__lt__`: Nhỏ hơn (`<`)
- `__le__`: Nhỏ hơn hoặc bằng (`<=`)
- `__gt__`: Lớn hơn (`>`)
- `__ge__`: Lớn hơn hoặc bằng (`>=`)

Thay vì phải tự viết cả 5 phương thức, decorator `@total_ordering` từ module `functools` cho phép bạn chỉ cần viết **`__eq__`** và **`__lt__`**, Python sẽ **tự động sinh ra toàn bộ các phép so sánh còn lại** (`<=`, `>`, `>=`)!

```python
from functools import total_ordering

@total_ordering
class SanPham:
    def __init__(self, ten: str, gia: float):
        self.ten = ten
        self.gia = gia

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SanPham): return False
        return self.gia == other.gia

    def __lt__(self, other: SanPham) -> bool:
        if not isinstance(other, SanPham): return NotImplemented
        return self.gia < other.gia
    # Nhờ @total_ordering, các phép sp1 > sp2, sp1 <= sp2, sp1 >= sp2 tự động hoạt động!
```

---

### Nhóm 3: Giá trị đúng/sai Logic với `__bool__`
Khi bạn viết `if gio_hang:`, Python sẽ kích hoạt phương thức ma thuật **`__bool__`**:
- Nếu `__bool__` trả về `True`: đối tượng được coi là có dữ liệu (Truthy).
- Nếu `__bool__` trả về `False`: đối tượng được coi là rỗng (Falsy).
- Nếu lớp không có `__bool__`, Python sẽ tìm tới `__len__`: nếu độ dài `> 0` là `True`, `= 0` là `False`.

---

### Nhóm 4: Nạp chồng toán tử số học (Operator Overloading: `+`, `*`, `==`, `abs`)
Bạn muốn xây dựng một lớp Vector 2D trong toán học hoặc đồ họa game:
- Bạn muốn lấy `v1 + v2` ra vector mới.
- Bạn muốn lấy `v1 * 3` để nhân số vô hướng.
- Bạn muốn dùng hàm `abs(v1)` để tính độ dài đoạn thẳng!

> [!TIP]
> Từ Python 3.14+ (PEP 649/749), chú thích kiểu được đánh giá hoãn lại nên bạn có thể viết thẳng `other: Vector2D` và `-> Vector2D` ngay bên trong thân lớp `Vector2D` mà **không cần dấu ngoặc kép `"Vector2D"`**!

```python
class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # Nạp chồng dấu '+'
    def __add__(self, other: Vector2D) -> Vector2D:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    # Nạp chồng dấu '*'
    def __mul__(self, scalar: float) -> Vector2D:
        return Vector2D(self.x * scalar, self.y * scalar)

    # Nạp chồng hàm abs() để tính độ dài Pythagore
    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5
```

---

### Nhóm 5: Giả lập Container (`len`, `[]`, `in`) và Callable Instance (`__call__`)
Bạn có một lớp Giỏ Hàng (`GioHang`). Bạn muốn người dùng có thể:
1. Gọi `len(gio)` để biết có bao nhiêu món.
2. Gọi `gio[0]` để lấy món đầu tiên.
3. Gọi `'Bàn phím' in gio` để kiểm tra có hàng không.
4. Gọi trực tiếp đối tượng `gio("VOUCHER_GIAM_GIA")` như một hàm để áp mã giảm giá!

```python
class GioHang:
    def __init__(self):
        self._san_pham = []

    def them(self, ten: str):
        self._san_pham.append(ten)

    def __len__(self) -> int:
        return len(self._san_pham)

    def __getitem__(self, index: int) -> str:
        return self._san_pham[index]

    def __contains__(self, item: str) -> bool:
        return item in self._san_pham

    # Cho phép gọi đối tượng như một hàm: gio("MA_VOUCHER")
    def __call__(self, voucher: str) -> str:
        return f"Áp dụng thành công mã voucher '{voucher}' cho giỏ hàng gồm {len(self._san_pham)} món!"
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Toàn bộ mã nguồn thực thi đầy đủ (gồm `NguoiDung`, `SanPham`, `Vector2D`, `GioHang`) nằm tại tệp [03_magic_dunder_methods.py](03_magic_dunder_methods.py).

### Kết quả hiển thị khi chạy `python 03_magic_dunder_methods.py`:
```text
--- 1. PHÂN BIỆT __STR__ VS __REPR__ VÀ CẠM BẪY IN LIST ---
  * print(u1) [gọi __str__]         : Nguyễn Văn An (Quản trị viên)
  * repr(u1)  [gọi __repr__]        : NguoiDung(ten='Nguyễn Văn An', vai_tro='Quản trị viên')
  * print([u1, u2]) [in trong List] : [NguoiDung(ten='Nguyễn Văn An', vai_tro='Quản trị viên'), NguoiDung(ten='Trần Thị Bình', vai_tro='Khách hàng')]

--- 2. NẠP CHỒNG SO SÁNH VỚI @TOTAL_ORDERING ---
  * So sánh bằng (==)        : sp_chuot == sp_phim -> False
  * So sánh nhỏ hơn (<)      : sp_chuot < sp_phim  -> True
  * Tự động suy luận (> )    : sp_chuot > sp_phim  -> False
  * Tự động suy luận (<=)    : sp_chuot <= sp_phim -> True

--- 3. TOÁN TỬ SỐ HỌC VỚI VECTOR2D ---
  * v1 + v2 (Phép cộng vector) : (6, 8)
  * v1 * 3  (Nhân với số thực) : (6, 9)
  * Độ dài vector abs(v1)      : 3.61

--- 4. CONTAINER PROTOCOL, __BOOL__ VÀ CALLABLE INSTANCE ---
  * Giỏ hàng mới tạo có rỗng không? bool(gio) = False
  * Sau khi thêm hàng, bool(gio) = True
  * len(gio)             : 3 món
  * gio[1] (lấy index 1) : Chuột không dây
  * 'Màn hình 4K' in gio : True
  * Gọi gio('GIAM50K')   : Áp dụng thành công mã voucher: 'GIAM50K' cho giỏ hàng gồm 3 món đồ!
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Hay Gặp

> [!WARNING]
> **Cạm bẫy 1: Ghi đè `__eq__` làm mất `__hash__`!**
> Khi bạn tự định nghĩa `__eq__` trong một class, Python tự động gán `__hash__ = None`. Đối tượng của bạn sẽ **không thể làm key trong `dict` hoặc đưa vào `set`** (`TypeError: unhashable type`). Nếu đối tượng là bất biến và cần dùng trong `set`/`dict`, hãy định nghĩa thêm `__hash__` (hoặc dùng `@dataclass(frozen=True)`).

> [!WARNING]
> **Cạm bẫy 2: Ném `TypeError` thay vì trả về `NotImplemented` trong toán tử nhị phân (`__add__`, `__lt__`, ...)**
> - ❌ `if not isinstance(other, Vector2D): raise TypeError(...)` ➔ Chặn mất cơ hội để `other.__radd__` xử lý!
> - ✅ `if not isinstance(other, Vector2D): return NotImplemented` ➔ Python sẽ tự thử toán tử phản chiếu (`__radd__`) rồi mới báo `TypeError` nếu cả hai đều không hỗ trợ.

> [!NOTE]
> **Cạm bẫy 3: Chỉ viết `__str__` mà quên `__repr__`**
> Khi in `list` hoặc `dict` chứa đối tượng, Python luôn gọi `__repr__`, không gọi `__str__`. Hãy luôn định nghĩa `__repr__` trước tiên!

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Bài 1: Nạp chồng phép cộng và so sánh cho lớp `TienTe`
Tạo lớp `TienTe(so_tien, don_vi="VND")` hỗ trợ `__repr__`, `__str__` (ví dụ `"150,000 VND"`), `__add__` (nếu khác đơn vị thì ném `ValueError`), và `__eq__`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class TienTe:
    def __init__(self, so_tien: float, don_vi: str = "VND") -> None:
        self.so_tien = so_tien
        self.don_vi = don_vi

    def __repr__(self) -> str:
        return f"TienTe(so_tien={self.so_tien}, don_vi={self.don_vi!r})"

    def __str__(self) -> str:
        return f"{self.so_tien:,.0f} {self.don_vi}"

    def __add__(self, other: TienTe) -> TienTe:
        if not isinstance(other, TienTe):
            return NotImplemented
        if self.don_vi != other.don_vi:
            raise ValueError(f"Không thể cộng {self.don_vi} với {other.don_vi}!")
        return TienTe(self.so_tien + other.so_tien, self.don_vi)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TienTe):
            return NotImplemented
        return self.so_tien == other.so_tien and self.don_vi == other.don_vi

t1 = TienTe(100_000)
t2 = TienTe(50_000)
print(t1 + t2)                 # 150,000 VND
print(t1 == TienTe(100_000))   # True
```
</details>

### Bài 2: Giả lập Container & `__bool__` cho `TuSach`
Tạo lớp `TuSach` lưu danh sách tên sách, cài đặt `__len__`, `__getitem__`, `__contains__`, và `__bool__` (trả về `True` khi có ít nhất 1 cuốn sách).

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class TuSach:
    def __init__(self, sach: list[str] | None = None) -> None:
        self._sach = list(sach) if sach else []

    def __len__(self) -> int:
        return len(self._sach)

    def __getitem__(self, idx: int) -> str:
        return self._sach[idx]

    def __contains__(self, ten: str) -> bool:
        return ten in self._sach

    def __bool__(self) -> bool:
        return bool(self._sach)

tu = TuSach(["Python 3.15", "Clean Code"])
print(bool(tu), len(tu), tu[0], "Clean Code" in tu)  # True 2 Python 3.15 True
```
</details>

### Bài 3: Đối tượng gọi như hàm (`__call__`)
Viết lớp `BoNhan(he_so: int)` cài đặt `__call__(self, x: int) -> int` sao cho `nhan_3 = BoNhan(3); nhan_3(10)` trả về `30`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class BoNhan:
    def __init__(self, he_so: int) -> None:
        self.he_so = he_so

    def __call__(self, x: int) -> int:
        return self.he_so * x

nhan_3 = BoNhan(3)
print(nhan_3(10))  # 30
```
</details>

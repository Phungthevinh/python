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

    def __lt__(self, other: "SanPham") -> bool:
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

### Nhóm 2: Nạp chồng toán tử (Operator Overloading: `+`, `*`, `==`, `abs`)
Bạn muốn xây dựng một lớp Vector 2D trong toán học hoặc đồ họa game:
- Bạn muốn lấy `v1 + v2` ra vector mới.
- Bạn muốn lấy `v1 * 3` để nhân số vô hướng.
- Bạn muốn dùng hàm `abs(v1)` để tính độ dài đoạn thẳng!

```python
class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # Nạp chồng dấu '+'
    def __add__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x + other.x, self.y + other.y)

    # Nạp chồng dấu '*'
    def __mul__(self, scalar: float) -> "Vector2D":
        return Vector2D(self.x * scalar, self.y * scalar)

    # Nạp chồng hàm abs() để tính độ dài Pythagore
    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5
```

---

### Nhóm 3: Giả lập Container (`len`, `[]`, `in`) và Callable Instance (`__call__`)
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

```python
# File: 03_magic_dunder_methods.py

class Vector2D:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar: float | int) -> "Vector2D":
        return Vector2D(self.x * scalar, self.y * scalar)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


class GioHang:
    def __init__(self) -> None:
        self._san_pham: list[str] = []

    def them(self, ten: str) -> None:
        self._san_pham.append(ten)

    def __len__(self) -> int:
        return len(self._san_pham)

    def __getitem__(self, index: int) -> str:
        return self._san_pham[index]

    def __contains__(self, item: str) -> bool:
        return item in self._san_pham

    def __call__(self, voucher: str) -> str:
        return f"Áp dụng mã voucher '{voucher}' cho giỏ hàng {len(self._san_pham)} món thành công!"


# --- THỰC THI CHƯƠNG TRÌNH VÀ KIỂM TRA ĐẦU VÀO / ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO PHƯƠNG THỨC MA THUẬT (MAGIC DUNDER METHODS)")
    print("=" * 70)

    # 1. Thao tác Vector
    v1 = Vector2D(2, 3)
    v2 = Vector2D(4, 5)

    print("\n--- 1. NẠP CHỒNG TOÁN TỬ VỚI VECTOR2D ---")
    print(f"--- INPUT ---: v1 = {repr(v1)}, v2 = {repr(v2)}")
    print("--- OUTPUT ---:")
    print(f"  * v1 + v2 (Phép cộng vector) : {v1 + v2}")
    print(f"  * v1 * 3  (Nhân số vô hướng) : {v1 * 3}")
    print(f"  * abs(v1) (Độ dài đoạn thẳng): {abs(v1):.2f}")
    print(f"  * So sánh v1 == v2           : {v1 == v2}")

    # 2. Thao tác Container và Callable
    print("\n--- 2. CONTAINER EMULATION VÀ GỌI ĐỐI TƯỢNG (__CALL__) ---")
    gio = GioHang()
    gio.them("Bàn phím cơ")
    gio.them("Chuột không dây")
    gio.them("Màn hình 4K")

    print("--- INPUT ---: Đã thêm 3 sản phẩm vào giỏ hàng")
    print("--- OUTPUT ---:")
    print(f"  * len(gio)                  : {len(gio)} sản phẩm")
    print(f"  * gio[1] (lấy theo index 1) : {gio[1]}")
    print(f"  * 'Màn hình 4K' in gio      : {'Màn hình 4K' in gio}")
    print(f"  * Gọi gio('GIAM50K')        : {gio('GIAM50K')}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

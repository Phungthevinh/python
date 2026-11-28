# 📘 BÀI 04: DATACLASS VÀ PROTOCOL - TỰ ĐỘNG HÓA MÃ NGUỒN VÀ GIAO DIỆN TĨNH

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ giải quyết 2 bài toán lớn trong kiến trúc phần mềm Python hiện đại:
1. **Làm sao để tạo các lớp chứa dữ liệu siêu tốc, loại bỏ 80% mã nguồn thừa lặp lại bằng `@dataclass`?**
2. **Tại sao Python đã có Lớp trừu tượng `ABC` nhưng vẫn sinh ra `typing.Protocol` (PEP 544)? Sự khác biệt giữa Kế thừa danh nghĩa (Nominal Subtyping) và Tương thích cấu trúc (Structural Subtyping) là gì?**

---

## 💡 1. Mổ Xẻ Sức Mạnh Của `@dataclass`

### 1.1. So sánh trực quan: Trước và Sau khi dùng Dataclass
Giả sử bạn cần tạo lớp `SanPham` có 3 thuộc tính: Tên, Giá, Thể loại.

#### ❌ Cách viết thủ công cũ (30 dòng code mệt mỏi):
```python
class SanPhamCu:
    def __init__(self, ten: str, gia: float, the_loai: str = "Chung"):
        self.ten = ten
        self.gia = gia
        self.the_loai = the_loai

    # Phải tự viết __repr__ để in ra không bị chuỗi khó hiểu <__main__.SanPham object at 0x00...>
    def __repr__(self):
        return f"SanPham(ten='{self.ten}', gia={self.gia}, the_loai='{self.the_loai}')"

    # Phải tự viết __eq__ để so sánh sp1 == sp2 xem có cùng dữ liệu không
    def __eq__(self, other):
        if not isinstance(other, SanPhamCu):
            return False
        return (self.ten, self.gia, self.the_loai) == (other.ten, other.gia, other.the_loai)
```

#### ✅ Cách viết hiện đại với `@dataclass` (Chỉ đúng 5 dòng!):
```python
from dataclasses import dataclass

@dataclass
class SanPhamMoi:
    ten: str
    gia: float
    the_loai: str = "Chung"
```
Python sẽ **tự động phân tích các kiểu dữ liệu khai báo** và âm thầm sinh ra toàn bộ `__init__`, `__repr__`, `__eq__` với độ chuẩn xác tuyệt đối!

---

### 1.2. Các Tham Số Nâng Cao Cực Hay Trong `@dataclass`

```python
from dataclasses import dataclass, field

@dataclass(order=True, frozen=True)
class SanPhamNangCao:
    # 1. order=True: Tự động sinh ra các toán tử so sánh <, <=, >, >= dựa theo thứ tự khai báo các trường!
    # 2. frozen=True: Khóa cứng đối tượng thành BẤT BIẾN (Read-Only). 
    #                 Bất kỳ ai cố tình sửa sp.gia = 100 sẽ bị ném ra lỗi FrozenInstanceError!
    
    # 3. sort_index: Dùng riêng để làm tiêu chí sắp xếp, không hiển thị trong hàm __init__ lẫn __repr__
    sort_index: float = field(init=False, repr=False)
    ten: str
    gia: float
    the_loai: str = "Chung"

    # Hàm __post_init__ tự động chạy ngay sau khi __init__ hoàn thành
    def __post_init__(self) -> None:
        # Trong dataclass bị khóa frozen=True, muốn gán giá trị khởi tạo phải thông qua object.__setattr__
        object.__setattr__(self, "sort_index", self.gia)
```

### 1.3. Cạm Bẫy Chết Người Của Người Mới: Giá Trị Mặc Định Có Thể Thay Đổi & `default_factory`

> [!CAUTION]
> **Cạm bẫy danh sách mặc định trong Dataclass:**
> Khi muốn một trường mặc định là danh sách rỗng `[]` hoặc từ điển rỗng `{}`:
> ```python
> # ❌ SAI LẦM: Gán trực tiếp list rỗng
> @dataclass
> class GioHang:
>     khach: str
>     mon_hang: list = []  
> # Ném lỗi ngay khi biên dịch: ValueError: mutable default <class 'list'> for field mon_hang is not allowed: use default_factory
> ```
> **Vì sao Python cấm?** Vì nếu gán `[]`, tất cả các đối tượng `GioHang` tạo ra sẽ **dùng chung một danh sách duy nhất trong RAM**! Người này thêm hàng sẽ làm xuất hiện hàng trong giỏ của người kia!
> 
> **Cách sửa chuẩn xác 100%**: Dùng `field(default_factory=list)` hoặc `field(default_factory=dict)`:
> ```python
> from dataclasses import dataclass, field
> 
> @dataclass
> class GioHang:
>     khach: str
>     mon_hang: list[str] = field(default_factory=list)  # ✅ Mỗi đối tượng sinh ra một list mới toanh!
> ```

### 1.4. Chuyển Đổi & Tạo Bản Sao Hiện Đại: `asdict()`, `astuple()`, `replace()`, `slots=True`, `kw_only=True`
Để tối ưu hiệu năng và xử lý dữ liệu bất biến chuẩn Python 3.10–3.15:
- **`slots=True`**: Bỏ `__dict__` của instance ➔ giảm ~40–50% RAM và tăng tốc truy cập thuộc tính.
- **`kw_only=True`**: Bắt buộc truyền tham số bằng tên (keyword) khi khởi tạo ➔ tránh nhầm thứ tự đối số.
- **`dataclasses.replace(obj, ...)`**: Tạo bản sao mới với một vài trường thay đổi (cực hữu ích với `frozen=True`).
- **Tương thích Python 3.14–3.15**:
  - Nhờ **PEP 649/749 (Deferred Annotations)**, dataclass tự tham chiếu (như `parent: TreeNode | None = None`) hoạt động tự nhiên **không cần dấu ngoặc kép**.
  - Nhờ **PEP 814 (`frozendict` built-in trên Python 3.15)**, bạn có thể lưu từ điển bất biến/hashable trực tiếp trong `@dataclass(frozen=True)`.

```python
from dataclasses import dataclass, asdict, astuple, replace

@dataclass(frozen=True, slots=True, kw_only=True)
class CauHinh:
    host: str
    port: int = 8080
    meta: frozendict[str, str] = frozendict({"env": "prod"})

cfg1 = CauHinh(host="localhost")
cfg2 = replace(cfg1, port=9000)  # Bản sao mới, cfg1 không đổi!
print(asdict(cfg1))
print(astuple(cfg2))
```

---

## 📜 2. Protocol (PEP 544) Là Gì? Vì Sao Lại Cần Nó Khi Đã Có `ABC`?

| Tiêu chí | `abc.ABC` (Nominal Subtyping) | `typing.Protocol` (Structural Subtyping) |
| :--- | :--- | :--- |
| **Cách ràng buộc** | Lớp con bắt buộc kế thừa tường minh `class A(Cha):` | Chỉ cần có đủ tên phương thức/thuộc tính khớp chữ ký |
| **Áp dụng cho lớp bên thứ 3** | Khó (không sửa được mã nguồn thư viện ngoài) | ✅ Rất dễ — lớp ngoài tự động thỏa mãn |
| **Kiểm tra lúc chạy** | Chặn ngay khi khởi tạo đối tượng thiếu `@abstractmethod` | Cần `@runtime_checkable` để dùng `isinstance()` |
| **Khi nào nên dùng** | Khi muốn chia sẻ code dùng chung (Template Method) | Khi định nghĩa giao diện thuần túy theo triết lý Duck Typing |

### 2.1. Lớp trừu tượng `ABC` (Nominal Subtyping - Kế thừa danh nghĩa)
- Bắt buộc lớp con phải **ghi rõ ràng tên cha** trong dấu ngoặc đơn:
  ```python
  class Loa(ThietBiPhatAmThanh): # Bắt buộc phải có chữ ThietBiPhatAmThanh ở đây!
      ...
  ```
- **Nhược điểm lớn:** Nếu bạn dùng một thư viện của bên thứ ba (Third-party library) viết sẵn một class `LoaNgoai`, họ không hề kế thừa từ `ThietBiPhatAmThanh` của bạn. Bạn **hoàn toàn bó tay, không thể ép lớp của họ kế thừa lớp của bạn được**!

### 2.2. Giao thức `typing.Protocol` (Structural Subtyping - Duck Typing có kiểm tra tĩnh)
- `Protocol` nói rằng:  
  > *"Tôi không quan tâm bạn là con cái nhà ai, tôi không cần bạn phải viết tên tôi trong dấu ngoặc `class Loa(Protocol)`. Chỉ cần bên trong bạn **có một hàm tên là `phat()`**, thì bạn ĐƯỢC CHẤP NHẬN!"*

```python
from typing import Protocol, runtime_checkable

# @runtime_checkable cho phép dùng lệnh isinstance(obj, PhatAmThanh) trong lúc chạy code!
@runtime_checkable
class PhatAmThanh(Protocol):
    """Bất kỳ lớp nào có hàm phat() trả về chuỗi str đều tự động thỏa mãn Protocol này!"""
    def phat(self) -> str:
        ...

# Lớp LoaBluetooth KHÔNG HỀ kế thừa PhatAmThanh:
class LoaBluetooth:
    def phat(self) -> str:
        return "Loa Bluetooth: 🎵 Đang phát nhạc Hi-Res..."

# Lớp CoiBaoDong KHÔNG HỀ kế thừa PhatAmThanh:
class CoiBaoDong:
    def phat(self) -> str:
        return "Còi Báo Động: 🚨 Bíp bíp bíp! Nguy hiểm!"
```

Cả hai lớp trên hoàn toàn độc lập, nhưng nhờ có **`Protocol`**, công cụ kiểm tra kiểu tĩnh (VS Code, Mypy) và hàm `isinstance()` đều xác nhận chúng **100% tương thích hợp đồng**!

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Toàn bộ mã nguồn thực thi nằm tại tệp [04_dataclass_va_protocol.py](04_dataclass_va_protocol.py).

### Kết quả hiển thị khi chạy `python 04_dataclass_va_protocol.py`:
```text
--- 1. DATACLASS SẮP XẾP VÀ BẤT BIẾN (FROZEN) ---
Danh sách sau khi sắp xếp tự động theo giá tiền (order=True):
  * Chuột Gaming       : 80.0 USD
  * Bàn phím cơ        : 150.0 USD
  * Tai nghe Hi-Res    : 250.0 USD

--- 1.2. DEFAULT_FACTORY, SLOTS/KW_ONLY, REPLACE & DEFERRED ANNOTATIONS ---
  * Gio 1: {'chu_so_huu': 'Nguyễn Văn An', 'danh_sach_mon': ['Laptop ThinkPad'], 'tags': {'VIP'}}
  * Gio 2 (list rỗng độc lập): {'chu_so_huu': 'Trần Thị Bình', 'danh_sach_mon': [], 'tags': set()}
  * Chuyển sp1 sang tuple: (150.0, 'Bàn phím cơ', 150.0, 'Phụ kiện')
  * CauHinh gốc -> replace(port=9000): CauHinh(host='localhost', port=9000, meta=frozendict({'env': 'prod'}))
  * TreeNode tự tham chiếu (PEP 649/749): TreeNode(gia_tri=2, cha=TreeNode(gia_tri=1, cha=None))

--- 2. PROTOCOL (STRUCTURAL DUCK TYPING) ---
  * LoaBluetooth là PhatAmThanh: True
  * CoiBaoDong là PhatAmThanh : True
  * Kích hoạt loa: Loa Bluetooth: 🎵 Đang phát nhạc chất lượng cao stereo...
  * Kích hoạt còi: Còi báo động: 🚨 Bíp bíp bíp! Cảnh báo nguy hiểm!
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Hay Gặp

> [!CAUTION]
> **Cạm bẫy 1: Mutable Default (`mon_hang: list[str] = []`)**
> Python chặn ngay lúc định nghĩa class bằng `ValueError`. Luôn dùng `field(default_factory=list)`.

> [!WARNING]
> **Cạm bẫy 2: `frozen=True` chỉ khóa gán lại thuộc tính, không khóa nội dung bên trong `list`/`dict`**
> Nếu một trường của dataclass `frozen=True` là `list`, người ta vẫn gọi được `obj.ds.append(1)`. Để bất biến thật sự, hãy dùng `tuple`, `frozenset` hoặc `frozendict` (Python 3.15+).

> [!NOTE]
> **Cạm bẫy 3: `@runtime_checkable` chỉ kiểm tra sự tồn tại của tên phương thức/thuộc tính**
> `isinstance(obj, MyProtocol)` **không kiểm tra kiểu tham số hay kiểu trả về** lúc chạy — việc kiểm tra chữ ký đầy đủ thuộc về static type checker (`mypy`, `pyright`, `ty`).

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Bài 1: Tạo `@dataclass` bất biến và tạo bản sao bằng `replace()`
Tạo `@dataclass(frozen=True, slots=True)` tên `TaiKhoan(ma: str, so_du: float)`. Dùng `dataclasses.replace()` tạo bản sao mới sau khi cộng thêm `500_000` vào số dư mà không thay đổi đối tượng gốc.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True, slots=True)
class TaiKhoan:
    ma: str
    so_du: float

tk1 = TaiKhoan("TK01", 1_000_000)
tk2 = replace(tk1, so_du=tk1.so_du + 500_000)
print(tk1)  # TaiKhoan(ma='TK01', so_du=1000000)
print(tk2)  # TaiKhoan(ma='TK01', so_du=1500000)
```
</details>

### Bài 2: Dùng `default_factory` và `order=True`
Tạo `@dataclass(order=True)` tên `HocVien(diem: float, ten: str, ky_nang: list[str] = field(default_factory=list))`. Sắp xếp danh sách 3 học viên theo điểm tăng dần.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class HocVien:
    diem: float
    ten: str
    ky_nang: list[str] = field(default_factory=list)

ds = [HocVien(8.5, "An"), HocVien(9.2, "Bình"), HocVien(7.0, "Chi")]
for hv in sorted(ds):
    print(hv.ten, hv.diem)
```
</details>

### Bài 3: Định nghĩa `Protocol` cho bộ lưu trữ dữ liệu
Viết `@runtime_checkable class BoLuuTru(Protocol)` yêu cầu phương thức `luu(self, khoa: str, gia_tri: str) -> None`. Tạo lớp `BoLuuTruRAM` (không kế thừa `BoLuuTru`) thỏa mãn giao thức và kiểm chứng bằng `isinstance()`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class BoLuuTru(Protocol):
    def luu(self, khoa: str, gia_tri: str) -> None: ...

class BoLuuTruRAM:
    def __init__(self) -> None:
        self._data: dict[str, str] = {}
    def luu(self, khoa: str, gia_tri: str) -> None:
        self._data[khoa] = gia_tri

ram = BoLuuTruRAM()
print("Thỏa mãn BoLuuTru?", isinstance(ram, BoLuuTru))  # True
ram.luu("token", "abc123")
```
</details>

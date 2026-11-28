# 🚀 BÀI 05: ENUM VÀ LỚP TRỪU TƯỢNG (ABC)

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Lại Cần Nó?

### 1.1. Enum – "Menu cố định của quán ăn"
Hãy tưởng tượng một quán cơm có thực đơn **chỉ gồm 3 món**. Khách không thể gọi món thứ 4. Trong code cũng vậy: trạng thái đơn hàng chỉ có thể là *Chờ xác nhận*, *Đang giao*, *Đã giao*.

Nếu không có Enum, người mới thường viết:
```python
trang_thai = 2      # 2 là gì? Đang giao? Đã giao? Ai biết!
```
Con số `2` này gọi là **"số ma thuật"** (magic number) – đọc code không ai hiểu, gõ nhầm thành `22` cũng không ai báo lỗi.

**Enum** (viết tắt của *enumeration* – "danh sách liệt kê") cho bạn đặt **tên** cho từng giá trị và **khóa** danh sách lại: không thêm, không sửa, không gõ nhầm.

| Loại | Ẩn dụ đời thực | Đặc điểm |
|---|---|---|
| `Enum` | Menu quán ăn | Chỉ có tên + giá trị, không so sánh trực tiếp với số |
| `IntEnum` | Số thứ tự trên áo cầu thủ | Là Enum **và** là số nguyên thật (cộng, so sánh được) |
| `StrEnum` | Nhãn dán chữ trên hộp | Là Enum **và** là chuỗi thật (dùng `.upper()`, so sánh với chữ) |
| `auto()` | Máy tự phát số thứ tự ở phòng khám | Tự đánh số 1, 2, 3… |
| `Flag` | Bộ công tắc điện, bật nhiều cái cùng lúc | Gộp nhiều giá trị bằng dấu `\|` |

### 1.2. ABC – "Bản thiết kế bắt buộc"
**ABC** (*Abstract Base Class* – lớp cơ sở trừu tượng) giống **hợp đồng nhượng quyền thương hiệu**: tập đoàn bảo "mọi chi nhánh BẮT BUỘC phải có quầy thanh toán", còn chi nhánh làm quầy kiểu gì thì tùy.

- **Lớp trừu tượng**: bản thiết kế, **không** được xây nhà trực tiếp từ nó.
- **`@abstractmethod`**: đánh dấu "hàm này con BẮT BUỘC tự viết".
- Quên viết? Python báo lỗi **ngay lúc tạo đối tượng**, không đợi đến khi chạy nửa chừng mới sập.

---

## 🛠️ 2. Cú Pháp & Cách Dùng

### 2.1. Enum cơ bản
```python
from enum import Enum, IntEnum, StrEnum, Flag, auto

class TrangThaiDon(Enum):
    CHO_XAC_NHAN = 1
    DANG_GIAO = 2
    DA_GIAO = 3

tt = TrangThaiDon.DANG_GIAO
print(tt.name)             # DANG_GIAO  (tên)
print(tt.value)            # 2          (giá trị)
print(TrangThaiDon(3))     # TrangThaiDon.DA_GIAO  (tra ngược từ giá trị)
for t in TrangThaiDon:     # duyệt qua tất cả
    print(t.name)
```
> Quy ước: tên thành viên viết **CHỮ HOA_GẠCH_DƯỚI**, giống hằng số.

### 2.2. So sánh: dùng `is` hoặc `==` với chính thành viên
```python
tt is TrangThaiDon.DANG_GIAO     # True – cách chuẩn
```

### 2.3. IntEnum và StrEnum
```python
class Thu(IntEnum):
    HAI = 2
    BA = 3

Thu.BA + 1        # 4   (dùng như số)
Thu.BA == 3       # True

class MauSac(StrEnum):
    DO = "do"
    XANH = "xanh"

MauSac.DO == "do"       # True
MauSac.DO.upper()       # 'DO'
```
> `StrEnum` có từ Python 3.11. Bản thường `Enum` thì `TrangThaiDon.DA_GIAO == 3` là **False**.

### 2.4. `auto()` – lười đánh số
```python
class Ngay(Enum):
    SANG = auto()    # 1
    TRUA = auto()    # 2
    TOI = auto()     # 3
```

### 2.5. Flag – gộp nhiều quyền
```python
class Quyen(Flag):
    DOC = auto()
    GHI = auto()
    XOA = auto()

q = Quyen.DOC | Quyen.GHI     # gộp (bật 2 công tắc)
Quyen.DOC in q                # True  (kiểm tra có quyền)
q & ~Quyen.GHI                # Quyen.DOC  (tắt công tắc GHI)
```

### 2.6. ABC và `@abstractmethod`
```python
from abc import ABC, abstractmethod

class PhuongThucThanhToan(ABC):
    @abstractmethod
    def thanh_toan(self, so_tien):
        """Con bắt buộc tự viết."""

    def in_hoa_don(self, so_tien):      # hàm thường: dùng chung
        return f"HÓA ĐƠN: {self.thanh_toan(so_tien)}"

class TienMat(PhuongThucThanhToan):
    def thanh_toan(self, so_tien):      # ✅ đã viết đủ
        return f"Trả tiền mặt {so_tien:,}đ"
```
Từng bước:
1. Lớp cha kế thừa `ABC`.
2. Đặt `@abstractmethod` lên hàm bắt buộc.
3. Lớp con viết lại đúng tên hàm đó.
4. Chỉ lớp con **đủ hàm** mới tạo được đối tượng.

### 2.7. Hai Kỹ Thuật Nâng Cao Rất Cần Thiết:
1. **Decorator `@unique` chống trùng lặp giá trị trong Enum**:
   Mặc định trong Python, 2 thành viên Enum có cùng giá trị thì cái thứ hai sẽ trở thành *alias* (bí danh) của cái thứ nhất mà không báo lỗi. Để bắt buộc mỗi thành viên phải có 1 giá trị duy nhất, hãy dùng `@unique`:
   ```python
   from enum import Enum, unique

   @unique
   class MaLoi(Enum):
       NOT_FOUND = 404
       BAD_REQUEST = 400
       # TRUNG_LAP = 404  # ❌ ValueError: duplicate values found in <enum 'MaLoi'>: TRUNG_LAP -> NOT_FOUND
   ```

2. **Thuộc tính trừu tượng (Abstract Property)**:
   Khi muốn ép buộc mọi lớp con phải có một thuộc tính cụ thể (chứ không chỉ phương thức), ta xếp chồng `@property` lên trên `@abstractmethod`:
   ```python
   class PhuongThucThanhToan(ABC):
       @property
       @abstractmethod
       def phi_dich_vu(self) -> float:
           """Bắt buộc lớp con phải định nghĩa mức phí dịch vụ."""
           pass
   ```

---

## 📥📤 3. Ví Dụ Thực Tế Minh Họa Đầy Đủ

Bài toán: cửa hàng online nhận đơn **1.500.000đ**, khách có thể trả bằng **tiền mặt** hoặc **thẻ ngân hàng**. Ta dùng Enum cho trạng thái và ABC cho cách thanh toán; sau đó cố tình thử 4 lỗi phổ biến.

```python
from abc import ABC, abstractmethod
from enum import Enum

class TrangThaiDon(Enum):
    CHO_XAC_NHAN = 1
    DANG_GIAO = 2
    DA_GIAO = 3

class PhuongThucThanhToan(ABC):
    @property
    @abstractmethod
    def ten_phuong_thuc(self) -> str:
        """Thuộc tính trừu tượng: lớp con bắt buộc cung cấp tên."""

    @abstractmethod
    def thanh_toan(self, so_tien: int) -> str:
        """Lớp con bắt buộc tự viết."""

    def in_hoa_don(self, so_tien: int) -> str:
        return f"HÓA ĐƠN [{self.ten_phuong_thuc}]: {self.thanh_toan(so_tien)}"

class TienMat(PhuongThucThanhToan):
    @property
    def ten_phuong_thuc(self) -> str:
        return "Tiền Mặt"

    def thanh_toan(self, so_tien: int) -> str:
        return f"Trả tiền mặt {so_tien:,}đ"

class TheNganHang(PhuongThucThanhToan):
    def __init__(self, so_the: str):
        self.so_the = so_the

    @property
    def ten_phuong_thuc(self) -> str:
        return "Thẻ Ngân Hàng"

    def thanh_toan(self, so_tien: int) -> str:
        return f"Quẹt thẻ ***{self.so_the[-4:]} số tiền {so_tien:,}đ"

class ViThieHam(PhuongThucThanhToan):
    """Quên viết thanh_toan."""

# --- INPUT ---
so_tien = 1500000
print("--- INPUT ---")
print(f"  * Số tiền: {so_tien}, trạng thái: {TrangThaiDon.CHO_XAC_NHAN.name}")

# --- OUTPUT ---
print("--- OUTPUT ---")
for cach in (TienMat(), TheNganHang("1234567890123456")):
    print(f"  * {cach.in_hoa_don(so_tien)}")

try:
    PhuongThucThanhToan()
except TypeError as e:
    print(f"  * Lỗi 1: {e}")
try:
    ViThieHam()
except TypeError as e:
    print(f"  * Lỗi 2: {e}")
try:
    TrangThaiDon(99)
except ValueError as e:
    print(f"  * Lỗi 3: {e}")
try:
    TrangThaiDon.DA_GIAO = 5
except AttributeError as e:
    print(f"  * Lỗi 4: {e}")
```

### Kết quả hiển thị trên màn hình:
```text
--- INPUT ---
  * Số tiền: 1500000, trạng thái: CHO_XAC_NHAN
--- OUTPUT ---
  * HÓA ĐƠN [Tiền Mặt]: Trả tiền mặt 1,500,000đ
  * HÓA ĐƠN [Thẻ Ngân Hàng]: Quẹt thẻ ***3456 số tiền 1,500,000đ
  * Lỗi 1: Can't instantiate abstract class PhuongThucThanhToan without an implementation for abstract methods 'ten_phuong_thuc', 'thanh_toan'
  * Lỗi 2: Can't instantiate abstract class ViThieHam without an implementation for abstract methods 'ten_phuong_thuc', 'thanh_toan'
  * Lỗi 3: 99 is not a valid TrangThaiDon
  * Lỗi 4: cannot reassign member 'DA_GIAO'
```

Điểm hay: hàm `in_hoa_don` viết **một lần** ở lớp cha, mọi cách thanh toán mới (ví MoMo, chuyển khoản…) chỉ cần viết `thanh_toan` là có hóa đơn ngay. Chạy file `05_enum_va_abc_lop_truu_tuong.py` để xem thêm phần Enum/Flag (kết quả nằm ở Phần 1, 2 của file).

Kết quả các phần Enum/Flag trong file `.py`:
```text
  * tt            : TrangThaiDon.DANG_GIAO
  * tt.value      : 2
  * Tra từ số 3   : TrangThaiDon.DA_GIAO
  * Thu.BA + 1    : 4
  * TrangThaiDon.DA_GIAO == 3: False
  * MauSac.DO == 'do': True
  * auto()        : [('SANG', 1), ('TRUA', 2), ('TOI', 3)]
  * quyen_user      : Quyen.DOC|GHI
  * Bỏ quyền GHI    : Quyen.DOC
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Hay Gặp

> [!WARNING]
> **Cạm bẫy 1: Tạo đối tượng trực tiếp từ lớp trừu tượng**
> ```python
> PhuongThucThanhToan()
> ```
> `TypeError: Can't instantiate abstract class PhuongThucThanhToan without an implementation for abstract method 'thanh_toan'`
> **Cách sửa:** tạo đối tượng từ lớp **con** (`TienMat()`), không phải từ bản thiết kế.

> [!WARNING]
> **Cạm bẫy 2: Lớp con quên viết hàm bắt buộc** (hoặc gõ sai tên hàm, ví dụ `thanhtoan`)
> Báo lỗi giống trên với tên lớp con. **Cách sửa:** viết đúng tên `thanh_toan`.

> [!WARNING]
> **Cạm bẫy 3: Tra giá trị không tồn tại**
> ```python
> TrangThaiDon(99)
> ```
> `ValueError: 99 is not a valid TrangThaiDon`
> **Cách sửa:** kiểm tra trước, hoặc bắt lỗi bằng `try/except ValueError`.

> [!WARNING]
> **Cạm bẫy 4: Muốn sửa thành viên Enum**
> `AttributeError: cannot reassign member 'DA_GIAO'` – Enum là menu đã in, không sửa được. Muốn thêm món thì sửa trực tiếp trong định nghĩa lớp.

> [!NOTE]
> **Cạm bẫy 5: Enum thường KHÔNG bằng số**
> `TrangThaiDon.DA_GIAO == 3` cho kết quả `False`, dù giá trị là 3. Hãy so sánh `== TrangThaiDon.DA_GIAO`, hoặc dùng `IntEnum` nếu thật sự cần so sánh với số (ví dụ mã trạng thái HTTP).

> [!NOTE]
> **Cạm bẫy 6: Đặt `@abstractmethod` nhưng lớp cha quên kế thừa `ABC`**
> Khi đó Python **không kiểm tra gì cả** – vẫn tạo được đối tượng, và bạn tưởng mình đã có "hợp đồng" nhưng thực tế vô hiệu.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

**Bài 1:** Tạo `Enum` tên `MucDo` gồm `THAP`, `TRUNG_BINH`, `CAO` dùng `auto()`. In ra tên và giá trị của từng mục.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from enum import Enum, auto

class MucDo(Enum):
    THAP = auto()
    TRUNG_BINH = auto()
    CAO = auto()

for m in MucDo:
    print(m.name, m.value)
# THAP 1
# TRUNG_BINH 2
# CAO 3
```
</details>

**Bài 2:** Tạo `Flag` tên `TienIch` gồm `WIFI`, `HO_BOI`, `GYM`. Một khách sạn có `WIFI | GYM`. Kiểm tra khách sạn có hồ bơi không.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from enum import Flag, auto

class TienIch(Flag):
    WIFI = auto()
    HO_BOI = auto()
    GYM = auto()

khach_san = TienIch.WIFI | TienIch.GYM
print(TienIch.HO_BOI in khach_san)   # False
print(TienIch.GYM in khach_san)      # True
```
</details>

**Bài 3:** Tạo lớp trừu tượng `HinhHoc` có hàm bắt buộc `dien_tich()`. Viết 2 lớp con `HinhVuong(canh)` và `HinhTron(r)` (dùng `3.14`). In diện tích của hình vuông cạnh 4 và hình tròn bán kính 2. Thử tạo `HinhHoc()` và bắt lỗi.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from abc import ABC, abstractmethod

class HinhHoc(ABC):
    @abstractmethod
    def dien_tich(self):
        ...

class HinhVuong(HinhHoc):
    def __init__(self, canh):
        self.canh = canh
    def dien_tich(self):
        return self.canh ** 2

class HinhTron(HinhHoc):
    def __init__(self, r):
        self.r = r
    def dien_tich(self):
        return 3.14 * self.r ** 2

print(HinhVuong(4).dien_tich())   # 16
print(HinhTron(2).dien_tich())    # 12.56
try:
    HinhHoc()
except TypeError as e:
    print("Lỗi:", e)
```
</details>

**Bài 4 (nâng cao):** Dùng `StrEnum` tạo `LoaiFile` gồm `ANH = "jpg"`, `VAN_BAN = "txt"`. Kiểm tra `"photo.jpg".endswith(LoaiFile.ANH)`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from enum import StrEnum

class LoaiFile(StrEnum):
    ANH = "jpg"
    VAN_BAN = "txt"

print("photo.jpg".endswith(LoaiFile.ANH))   # True
```
</details>

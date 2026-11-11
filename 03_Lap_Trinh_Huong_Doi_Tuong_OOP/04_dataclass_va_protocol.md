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

### 1.4. Chuyển Đổi Siêu Tốc Sang Dict và Tuple: `asdict()` & `astuple()`
Để gửi dữ liệu qua API hoặc lưu vào file JSON, thư viện `dataclasses` cung cấp 2 hàm tiện ích cực mạnh:
```python
from dataclasses import asdict, astuple

sp = SanPhamMoi("Chuột Không Dây", 250_000)
thong_tin_dict = asdict(sp)    # {'ten': 'Chuột Không Dây', 'gia': 250000, 'the_loai': 'Chung'}
thong_tin_tuple = astuple(sp)  # ('Chuột Không Dây', 250000, 'Chung')
```

---

## 📜 2. Protocol (PEP 544) Là Gì? Vì Sao Lại Cần Nó Khi Đã Có `ABC`?

Đây là phần khiến rất nhiều lập trình viên trung cấp bối rối. Hãy cùng so sánh:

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

```python
# File: 04_dataclass_va_protocol.py
from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable


# --- PHẦN 1: DATACLASS TỰ ĐỘNG SẮP XẾP THEO GIÁ TIỀN ---
@dataclass(order=True, frozen=True)
class SanPham:
    sort_index: float = field(init=False, repr=False)
    ten: str
    gia: float
    the_loai: str = "Phụ kiện"

    def __post_init__(self) -> None:
        object.__setattr__(self, "sort_index", self.gia)


# --- PHẦN 2: PROTOCOL ĐA HÌNH KHÔNG CẦN KẾ THỪA ---
@runtime_checkable
class PhatAmThanh(Protocol):
    def phat(self) -> str:
        ...


class LoaBluetooth:
    def phat(self) -> str:
        return "Loa Bluetooth: 🎵 Đang phát nhạc stereo sống động..."


class CoiBaoDong:
    def phat(self) -> str:
        return "Còi báo động: 🚨 Bíp bíp bíp! Cảnh báo đột nhập!"


def kich_hoat_thiet_bi(thiet_bi: PhatAmThanh) -> str:
    """Hàm chỉ yêu cầu đối tượng tuân thủ giao thức PhatAmThanh."""
    return thiet_bi.phat()


# --- THỰC THI CHƯƠNG TRÌNH VÀ KIỂM TRA ĐẦU VÀO / ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 04: DATACLASS VÀ PROTOCOL HIỆN ĐẠI")
    print("=" * 70)

    # 1. Dataclass demo
    sp1 = SanPham("Bàn phím cơ", 150.0)
    sp2 = SanPham("Chuột Gaming", 80.0)
    sp3 = SanPham("Tai nghe Hi-Res", 250.0)

    print("\n--- 1. DATACLASS TỰ ĐỘNG SẮP XẾP (ORDER=TRUE) ---")
    print("--- INPUT ---: 3 sản phẩm với giá [$150, $80, $250]")
    
    # Nhờ order=True và sort_index=self.gia, hàm sorted() tự biết cách xếp hạng theo giá
    danh_sach_sap_xep = sorted([sp1, sp2, sp3])
    print("--- OUTPUT ---: Danh sách sau khi tự động sắp xếp theo giá tăng dần:")
    for sp in danh_sach_sap_xep:
        print(f"  * {sp.ten:<18} : ${sp.gia}")

    # 2. Protocol demo
    print("\n--- 2. PROTOCOL VÀ KIỂM TRA TƯƠNG THÍCH VỚI ISINSTANCE ---")
    loa = LoaBluetooth()
    coi = CoiBaoDong()

    print("--- INPUT ---: Kiểm tra 2 đối tượng độc lập không hề kế thừa chung:")
    print("--- OUTPUT ---:")
    print(f"  * LoaBluetooth có tuân thủ PhatAmThanh? : {isinstance(loa, PhatAmThanh)}")
    print(f"  * CoiBaoDong có tuân thủ PhatAmThanh?  : {isinstance(coi, PhatAmThanh)}")
    print(f"  * Thực thi loa: {kich_hoat_thiet_bi(loa)}")
    print(f"  * Thực thi còi: {kich_hoat_thiet_bi(coi)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

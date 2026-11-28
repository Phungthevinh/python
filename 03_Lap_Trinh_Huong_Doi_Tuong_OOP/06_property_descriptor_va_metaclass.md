# 💎 BÀI 06: PROPERTY, DESCRIPTOR PROTOCOL VÀ METAPROGRAMMING

> **Góc nhìn người học**: Trong thế giới thực, bạn không bao giờ muốn ai đó tùy tiện thọc tay vào két sắt của mình để đổi số tiền thành con số âm. Nhưng bạn cũng không muốn mỗi lần xem số tiền lại phải làm một thủ tục rườm rà như điền đơn rút tiền (`get_so_du()`). Bạn muốn người ta **nhìn thấy số tiền tự nhiên như một thuộc tính (`tk.so_du`)**, nhưng khi ai đó cố tình gán tiền âm (`tk.so_du = -100`), chiếc két sắt sẽ **tự động kích hoạt còi báo động và chặn lại**! Đó chính là sức mạnh kỳ diệu của `@property` và `Descriptor` trong Python!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Nâng Cấp Kỹ Thuật Này?

Trong các ngôn ngữ như Java hay C++, người ta bị ám ảnh bởi việc viết hàng đống hàm `getTen()`, `setTen()`. Người mới học Python thường băn khoăn: *"Tại sao Python lại cho phép truy cập trực tiếp `obj.ten` mà không bắt viết hàm getter/setter?"*

Câu trả lời là: **Python có `@property`!**
1. **Tính Pythonic**: Bạn bắt đầu dự án đơn giản với thuộc tính công khai `self.diem = 8.5`.
2. Khi dự án lớn lên và cần kiểm tra điều kiện (điểm phải từ 0 đến 10), bạn **không cần phải sửa đổi code của toàn bộ khách hàng đang gọi `sv.diem`**. Bạn chỉ cần biến `diem` thành `@property` và `@diem.setter`! Giao diện bên ngoài vẫn giữ nguyên cú pháp gán biến quen thuộc, nhưng bên trong đã được bảo vệ nghiêm ngặt.
3. Khi bạn có 10 thuộc tính cùng cần kiểm tra "phải là số dương" (giá, chiều cao, cân nặng, số lượng...), nếu dùng 10 cái `@property` thì code sẽ lặp đi lặp lại rất mệt mỏi. Lúc này, **Descriptor Protocol** xuất hiện để gom logic kiểm tra thành một lớp dùng chung!

---

## 2. Bảng Phân Biệt Các Loại Phương Thức & Cú Pháp Nâng Cao

### So sánh 3 loại phương thức trong Class:
| Loại phương thức | Ký hiệu Decorator | Tham số đầu tiên | Mục đích sử dụng |
| :--- | :--- | :--- | :--- |
| **Instance Method** (Cá thể) | Không có decorator | `self` (đối tượng hiện tại) | Thao tác trên dữ liệu riêng của từng đối tượng |
| **Class Method** (Cấp Lớp) | `@classmethod` | `cls` (bản thân Class) | Thao tác trên biến chung của lớp; làm hàm tạo phụ (Factory) |
| **Static Method** (Tĩnh) | `@staticmethod` | Không có `self` hay `cls` | Hàm tiện ích độc lập, gom vào class cho gọn gàng logic |

### Bảng tóm tắt Descriptor & Metaprogramming:
| Kỹ thuật | Cú pháp then chốt | Ý nghĩa thực tiễn |
| :--- | :--- | :--- |
| **Property Getter** | `@property def ten(self):` | Đọc thuộc tính như biến thường, có thể tính toán động (computed) |
| **Property Setter** | `@ten.setter def ten(self, val):` | Bắt chặn hành vi gán `obj.ten = val` để kiểm tra tính hợp lệ |
| **Property Deleter** | `@ten.deleter def ten(self):` | Bắt chặn hành vi xóa `del obj.ten` để dọn dẹp hoặc cấm xóa |
| **Descriptor Protocol** | `__get__`, `__set__`, `__set_name__` | Tái sử dụng logic getter/setter cho nhiều thuộc tính ở nhiều class |
| **`__init_subclass__`** | `def __init_subclass__(cls, **kwargs):` | Tự động chạy khi có lớp con kế thừa (Plugin registration, validation) |
| **Metaclass** | `class Meta(type): ...` | Bản thiết kế để tạo ra Class. Chỉ dùng trong các thư viện lớn như Django, Pydantic |

> [!NOTE]
> *"Metaclasses are deeper magic than 99% of users should ever worry about. If you wonder whether you need them, you don't."* — **Tim Peters** (Tác giả The Zen of Python). Thay vì dùng Metaclass phức tạp, hãy ưu tiên dùng `__init_subclass__` từ Python 3.6+!

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm trong tệp `06_property_descriptor_va_metaclass.py`.

### 3.1. Đóng gói bảo vệ thuộc tính với `@property`, `@setter` và `@deleter`
```python
class NhanVien:
    def __init__(self, ten: str, luong_ngay: float):
        self.ten = ten
        self._luong_ngay = luong_ngay

    @property
    def luong_ngay(self) -> float:
        return self._luong_ngay

    @luong_ngay.setter
    def luong_ngay(self, gia_tri: float):
        if gia_tri <= 0:
            raise ValueError("Lương một ngày phải lớn hơn 0!")
        self._luong_ngay = float(gia_tri)

    @luong_ngay.deleter
    def luong_ngay(self):
        # Ngăn chặn hành vi vô tình xóa mất thuộc tính lương
        raise AttributeError("Cấm xóa thuộc tính lương của nhân viên!")

    @property
    def luong_thang_du_kien(self) -> float:
        """Thuộc tính tính toán động: tự tính mà không cần lưu vào biến"""
        return self._luong_ngay * 22
```

### 3.2. Viết Descriptor kiểm tra số dương tái sử dụng
```python
class SoDuong:
    def __set_name__(self, owner, name):
        self.ten_bien = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.ten_bien, 0)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(f"Thuộc tính '{self.ten_bien[1:]}' phải lớn hơn 0!")
        setattr(instance, self.ten_bien, value)

class DonHang:
    # Cả gia và so_luong đều được bảo vệ tự động!
    don_gia = SoDuong()
    so_luong = SoDuong()

    def __init__(self, don_gia: float, so_luong: int):
        self.don_gia = don_gia
        self.so_luong = so_luong
```

### 3.3. Nhập môn Metaclass (Bản thiết kế tạo ra Class)
```python
class BatBuocDocstringMeta(type):
    """Metaclass kiểm tra mọi class tạo ra đều phải có docstring."""
    def __new__(mcls, name, bases, namespace):
        if not namespace.get("__doc__"):
            raise TypeError(f"Lớp '{name}' bắt buộc phải có docstring!")
        return super().__new__(mcls, name, bases, namespace)

class DichVuHopLe(metaclass=BatBuocDocstringMeta):
    """Lớp hợp lệ vì có docstring."""
    pass
```

### 3.4. Kết quả hiển thị khi chạy `python 06_property_descriptor_va_metaclass.py`:
```text
[PHẦN 1: @property & Setter]
Chủ tài khoản: Nguyễn Văn An | Số dư: 5,000,000 VND
Số dư mới cập nhật: 8000000.0
Bắt lỗi khi gán số dư âm: Số dư không thể là số âm! Bạn đã truyền: -200000
Bắt lỗi khi cố tình xóa số dư (Deleter): Bảo mật: Không được phép xóa thuộc tính số dư tài khoản!

[PHẦN 2: @classmethod & @staticmethod]
Người dùng 1: Xin chào, tôi là Bình, 25 tuổi.
Người dùng 2: Xin chào, tôi là Cường, 30 tuổi.
Tổng số người dùng đã tạo: 2
Tuổi 15 có đủ tuổi lao động? False
Tuổi 25 có đủ tuổi lao động? True

[PHẦN 3: Descriptor Protocol]
Sản phẩm: Bàn phím cơ - Giá: 1,500,000 - SL: 10
Descriptor bắt lỗi gán sai: Thuộc tính 'gia' phải lớn hơn 0!

[PHẦN 4: __init_subclass__ & Metaprogramming]
  [Đăng ký Plugin mới]: Đã nạp plugin 'PluginBaoCaoPDF'
  [Đăng ký Plugin mới]: Đã nạp plugin 'PluginXuatExcel'
Tổng số plugin đã tự động đăng ký: 2
 - PluginBaoCaoPDF
 - PluginXuatExcel
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Đệ quy vô tận trong Setter do trùng tên biến
```python
# ❌ LỖI SAI KINH ĐIỂN CỰC KỲ PHỔ BIẾN:
class TamGiac:
    @property
    def canh(self):
        return self.canh # Lỗi: gọi lại chính @property này!

    @canh.setter
    def canh(self, val):
        self.canh = val # LỖI: Lại gọi tiếp @canh.setter -> Vòng lặp vô tận đệ quy!

# Kết quả: RecursionError: maximum recursion depth exceeded
```
- **Cách sửa đúng**: Biến nội bộ lưu trữ dữ liệu thật phải có thêm dấu gạch dưới phía trước, ví dụ `self._canh = val`.

### ⚠️ Bẫy 2: Gọi `@classmethod` mà truyền nhầm `self` thay vì `cls`
Khi viết `@classmethod`, đối số đầu tiên luôn đại diện cho Lớp (Class), quy ước đặt tên là `cls`. Đừng đặt là `self` vì sẽ gây nhầm lẫn nghiêm trọng cho người đọc code rằng đó là một phương thức của cá thể.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Xây dựng lớp Nhiệt độ (Celsius và Fahrenheit)
Tạo lớp `NhietDo` lưu trữ nhiệt độ Celsius (`_celsius`).
- Có `@property celsius` và setter (không cho phép nhiệt độ thấp hơn độ không tuyệt đối `-273.15°C`).
- Có `@property fahrenheit` tự động tính từ Celsius theo công thức: `F = C * 1.8 + 32`.
- Có `@fahrenheit.setter` cho phép người dùng gán độ F và tự động quy đổi ngược lại lưu vào `_celsius`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
class NhietDo:
    def __init__(self, celsius: float = 0.0):
        self.celsius = celsius # Tận dụng setter kiểm tra ngay từ đầu

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, val: float):
        if val < -273.15:
            raise ValueError("Nhiệt độ không thể thấp hơn độ không tuyệt đối (-273.15°C)!")
        self._celsius = float(val)

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 1.8 + 32

    @fahrenheit.setter
    def fahrenheit(self, val: float):
        # Quy đổi ngược F sang C: C = (F - 32) / 1.8
        self.celsius = (val - 32) / 1.8

# Thử nghiệm:
t = NhietDo(25)
print(f"25°C = {t.fahrenheit}°F") # 77.0°F

t.fahrenheit = 212
print(f"212°F = {t.celsius}°C")    # 100.0°C
```
</details>

---

### 📝 Bài tập 2: Hàm tạo phụ tạo đối tượng Học sinh từ chuỗi JSON
Cho lớp `HocSinh(ten, diem)`. Hãy viết một `@classmethod` có tên `tu_json(cls, chuoi_json: str)` sử dụng thư viện `json` để phân tích chuỗi `{"ten": "An", "diem": 9.5}` thành đối tượng `HocSinh`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import json

class HocSinh:
    def __init__(self, ten: str, diem: float):
        self.ten = ten
        self.diem = diem

    @classmethod
    def tu_json(cls, chuoi_json: str):
        du_lieu = json.loads(chuoi_json)
        return cls(ten=du_lieu["ten"], diem=float(du_lieu["diem"]))

    def __repr__(self):
        return f"HocSinh(ten='{self.ten}', diem={self.diem})"

raw = '{"ten": "Nguyễn Văn An", "diem": 9.5}'
hs = HocSinh.tu_json(raw)
print("Đối tượng tạo được:", hs)
```
</details>

---

### 📝 Bài tập 3: Tự động đăng ký các hình học bằng `__init_subclass__`
Xây dựng lớp cha `HinhHoc` có cơ chế tự động ghi nhận tất cả các lớp con kế thừa nó vào một từ điển `HinhHoc.danh_muc`. Khóa là tên hình (chữ thường, ví dụ `'tron'`, `'chunhat'`), giá trị là chính Class con đó.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
class HinhHoc:
    danh_muc = {}

    def __init_subclass__(cls, ten_goi: str, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.danh_muc[ten_goi.lower()] = cls
        print(f"-> Đã ghi nhận hình học: '{ten_goi}'")

class HinhTron(HinhHoc, ten_goi="tron"):
    pass

class HinhChuNhat(HinhHoc, ten_goi="chunhat"):
    pass

print("Danh mục hình đã đăng ký:", HinhHoc.danh_muc)
# Output: {'tron': <class '__main__.HinhTron'>, 'chunhat': <class '__main__.HinhChuNhat'>}
```
</details>


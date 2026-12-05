# 📘 BÀI 02: KẾ THỪA, ĐA HÌNH, LỚP TRỪU TƯỢNG (ABC) VÀ THUẬT TOÁN MRO

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ mổ xẻ chi tiết từng dòng code và cơ chế bên dưới của 4 khái niệm nền tảng trong Lập trình Hướng đối tượng (OOP) nâng cao:
1. **Kế thừa (Inheritance) & Bản chất của hàm `super()`**.
2. **Lớp cơ sở trừu tượng (Abstract Base Class - ABC)** và decorator `@abstractmethod`.
3. **Đa hình (Polymorphism) & Cơ chế Duck Typing**.
4. **Đa kế thừa (Multiple Inheritance) & Thuật toán phân giải thứ tự MRO (Method Resolution Order)**.

---

## 💡 1. Kế Thừa (Inheritance) & Bản Chất Của Hàm `super()`

### 1.1. Kế thừa để làm gì? Tại sao lại viết `class LopCon(Cha):`?

Hiểu đơn giản nhất: **Kế thừa giúp bạn không phải viết đi viết lại cùng một đoạn code cho những đối tượng có điểm chung, đồng thời dễ sửa chữa và mở rộng.**

Giả sử bạn làm hệ thống trường học với 3 đối tượng: `SinhVien`, `GiangVien`, `BaoVe` (hoặc 3 cổng thanh toán: `TheTinDung`, `ViMoMo`, `ChuyenKhoan`).
Cả 3 đều có phần chung (ví dụ `ten`, `email`, hàm `dang_nhap()`). Nếu không dùng kế thừa, bạn phải **copy-paste** đoạn code giống hệt nhau vào cả 3 class. Sau này cần sửa logic `dang_nhap()`, bạn phải mở cả 3 nơi để sửa ➔ rất dễ sót lỗi.

**Giải pháp:** Gom các điểm chung vào **Lớp Cha (Base / Parent Class)**, rồi dùng cú pháp `class LopCon(LopCha):` để các **Lớp Con (Derived / Child Class)** tự động thừa hưởng:

```python
# LỚP CHA: chứa những gì chung nhất
class NguoiDung:
    def __init__(self, ten: str, email: str):
        self.ten = ten
        self.email = email

    def dang_nhap(self) -> None:
        print(f"{self.ten} ({self.email}) đã đăng nhập thành công!")

# LỚP CON: đặt (NguoiDung) vào ngoặc để thừa hưởng toàn bộ __init__ và dang_nhap()
class SinhVien(NguoiDung):
    def nop_bai(self) -> None:  # Chỉ cần viết thêm hàm RIÊNG của SinhVien
        print(f"{self.ten} đã nộp bài tập!")

sv = SinhVien("An", "an@gmail.com")  # Dùng được __init__ của NguoiDung!
sv.dang_nhap()                       # Dùng được hàm của NguoiDung dù SinhVien không hề viết!
sv.nop_bai()                         # Dùng được hàm riêng của SinhVien!
```

**Cặp ngoặc `(LopCha)` trong `class LopCon(LopCha):` có 3 tác dụng cốt lõi:**
1. **Tự động thừa hưởng**: Mọi phương thức và thuộc tính lớp của `LopCha` tự động dùng được ở `LopCon` mà không cần viết lại.
2. **Cơ chế tìm kiếm (Lookup)**: Khi gọi `sv.dang_nhap()`, Python tìm trong `SinhVien` trước → không thấy → tự động đi ngược lên `NguoiDung` để chạy.
3. **Xác nhận quan hệ "Là một" (`IS-A`)**: Python hiểu `SinhVien` *là một* `NguoiDung` (`isinstance(sv, NguoiDung) == True`). *(Nếu viết `class A:` không có ngoặc, Python ngầm hiểu là `class A(object):`).*

```
       [Lớp Cha: ThanhToan]
           ▲          ▲
     kế thừa│          │kế thừa
           │          │
   [Lớp Con: The]  [Lớp Con: MoMo]
```

### 1.2. Các hình thức kế thừa phổ biến trong Python
Tùy vào bài toán thiết kế, kế thừa được chia thành các dạng chính:
- **Đơn kế thừa (Single Inheritance)**: 1 Lớp Con kế thừa từ 1 Lớp Cha (`class Cho(DongVat):`).
- **Kế thừa nhiều tầng (Multilevel Inheritance)**: Ông → Cha → Con (`TaiKhoan` → `TaiKhoanNganHang` → `TaiKhoanTietKiem`). Lớp cháu thừa hưởng toàn bộ thuộc tính và phương thức của cả cha lẫn ông.
- **Kế thừa phân cấp (Hierarchical Inheritance)**: Nhiều lớp con cùng kế thừa 1 lớp cha (ví dụ `ThanhToanThe`, `ThanhToanMoMo`, `ThanhToanVNPay` đều kế thừa `ThanhToan`).
- **Đa kế thừa (Multiple Inheritance)**: 1 lớp con kế thừa từ nhiều lớp cha cùng lúc (`class DonHang(ThanhToanTheTinDung, Loggable):`) — sẽ được mổ xẻ kỹ ở Mục 4.

### 1.3. Ghi đè (Overriding), Mở rộng (Extending) & Bản chất của `super()`
Người mới học thường thắc mắc: *"Tại sao phải viết `super().__init__(...)`?"* và *"Nếu muốn giữ lại logic cũ của cha rồi viết thêm logic mới thì sao?"*

```python
class TaiKhoanNganHang:
    loai_tien = "VND"  # Class attribute: lớp con tự động thừa hưởng

    def __init__(self, chu_tai_khoan: str, so_du: float):
        self.chu_tai_khoan = chu_tai_khoan
        self._so_du = so_du

    def thong_tin(self) -> str:
        return f"Chủ TK: {self.chu_tai_khoan} | Số dư: {self._so_du:,.0f} {self.loai_tien}"

class TaiKhoanTietKiem(TaiKhoanNganHang):
    def __init__(self, chu_tai_khoan: str, so_du: float, lai_suat: float):
        # 1. Gọi __init__ của lớp kế tiếp trong chuỗi MRO (ở đây là TaiKhoanNganHang)
        super().__init__(chu_tai_khoan, so_du)
        self.lai_suat = lai_suat

    # 2. Ghi đè (Override) & Mở rộng (Extend): giữ phần của cha + nối thêm phần của con
    def thong_tin(self) -> str:
        thong_tin_cha = super().thong_tin()
        return f"{thong_tin_cha} | Lãi suất: {self.lai_suat:.1%}/năm"
```

> [!IMPORTANT]
> **Bản chất thực sự của `super()`**:
> - `super()` **không đơn thuần** chỉ là "gọi Lớp Cha trực tiếp", mà chính xác là **ủy quyền cho lớp đứng kế tiếp trong chuỗi MRO (Method Resolution Order)**. Trong đơn kế thừa thì lớp kế tiếp đúng là Lớp Cha; nhưng trong đa kế thừa, `super()` giúp các lớp phối hợp với nhau để **không lớp nào bị gọi `__init__` 2 lần**.
> - Nếu quên gọi `super().__init__()` ở lớp con, các thuộc tính khởi tạo trong `__init__` của lớp cha (như `self.chu_tai_khoan`, `self._so_du`) sẽ **không tồn tại** trên đối tượng con, dẫn tới `AttributeError`.

### 1.4. Tầm vực thuộc tính khi kế thừa: `public`, `_protected` và `__private` (Name Mangling)
Khi kế thừa, không phải mọi thuộc tính của lớp cha đều truy cập giống nhau từ lớp con:

| Quy ước đặt tên | Ý nghĩa & Hành vi khi kế thừa | Khuyên dùng |
| :--- | :--- | :--- |
| `self.ten` (Public) | Lớp con và code bên ngoài đều đọc/ghi trực tiếp bình thường | Dùng cho API công khai |
| `self._so_du` (Protected) | Quy ước nội bộ: lớp con được phép truy cập, code ngoài nên hạn chế đụng trực tiếp | **Chuẩn mực** cho thuộc tính cần chia sẻ với lớp con |
| `self.__ma_pin` (Private) | Python thực hiện **Name Mangling**: tự động đổi tên thành `self._TaiKhoanNganHang__ma_pin` | Tránh bị lớp con vô tình ghi đè trùng tên |

```python
class Cha:
    def __init__(self):
        self._noi_bo = "Con đọc được"
        self.__bi_mat = "Con KHÔNG đọc trực tiếp được"

class Con(Cha):
    def kiem_tra(self):
        print(self._noi_bo)   # ✅ Chạy tốt: "Con đọc được"
        print(self.__bi_mat)  # ❌ AttributeError: 'Con' object has no attribute '_Con__bi_mat'
```
Lý do là trong lớp `Con`, `self.__bi_mat` bị đổi tên thành `self._Con__bi_mat`, khác với `self._Cha__bi_mat` của lớp cha!

---

## 📜 2. Lớp Trừu Tượng (Abstract Base Class - ABC) Là Gì?

### 2.1. Nỗi đau khi KHÔNG dùng ABC
Giả sử sếp giao việc:  
> *"Em hãy viết Lớp Cha `ThanhToan`. Sau đó bạn A sẽ viết lớp `ThanhToanThe`, bạn B sẽ viết lớp `ThanhToanMoMo`."*

Bạn viết Lớp Cha thông thường:
```python
class ThanhToan:
    def xu_ly(self, so_tien):
        pass  # Để trống cho lớp con tự viết
```
**Hậu quả xảy ra:**
- Bạn A đặt tên hàm là: `xu_ly_the()`
- Bạn B đặt tên hàm là: `thanh_toan_momo()`
- ➔ Không có sự thống nhất! Khi hệ thống gọi chung `xu_ly()`, chương trình sẽ bị sập vì mỗi người đặt tên hàm một kiểu!

### 2.2. Giải pháp: Dùng `abc.ABC` và `@abstractmethod` để lập "Hợp Đồng Bắt Buộc"

```python
from abc import ABC, abstractmethod

# Kế thừa từ ABC (Abstract Base Class) biến lớp này thành Lớp Trừu Tượng
class ThanhToan(ABC):

    # @abstractmethod đánh dấu: Đây là phương thức BẮT BUỘC lớp con phải tự viết lại!
    @abstractmethod
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        """Hàm này chỉ đóng vai trò khung sườn (Interface), không có code xử lý bên trong."""
        pass
```

### 2.3. Hai quy tắc thép của Abstract Class:
1. **Không thể tạo trực tiếp đối tượng từ lớp ABC**:
   ```python
   tt = ThanhToan()  
   # ❌ LỖI NGAY: TypeError: Can't instantiate abstract class ThanhToan without an implementation for abstract method 'xu_ly_giao_dich'
   ```
2. **Lớp con nếu quên viết lại (override) phương thức trừu tượng sẽ BỊ CẤM HOẠT ĐỘNG**:
   ```python
   class ThanhToanLoi(ThanhToan):
       pass  # Quên không viết hàm xu_ly_giao_dich

   obj = ThanhToanLoi()
   # ❌ LỖI NGAY: Python phát hiện ra lớp con chưa tuân thủ hợp đồng và chặn đứng ngay từ lúc khởi tạo!
   ```

---

## 🎭 3. Tính Đa Hình (Polymorphism) & Triết Lý Duck Typing

### 3.1. Tính Đa Hình Là Gì? (Giải thích bình dân dễ hiểu nhất)

Từ **"Đa hình" (Polymorphism)** xuất phát từ hai từ gốc Hy Lạp:
- `Poly` = Nhiều.
- `Morph` = Hình thái, dạng thể hiện.

👉 **Định nghĩa đơn giản**: Đa hình là khả năng **các đối tượng khác nhau có thể phản ứng với CÙNG MỘT HÀNH ĐỘNG theo CÁCH RIÊNG của mỗi đối tượng**.

#### 🌟 Ẩn dụ thực tế cuộc sống: Chiếc điều khiển từ xa (Remote)
Hãy tưởng tượng chiếc **nút "BẬT/TẮT" (Power)** trên điều khiển:
- Bạn chĩa vào **Chiếc TV** và bấm nút: TV sẽ bật màn hình hiển thị hình ảnh và âm thanh.
- Bạn chĩa vào **Máy điều hòa** và bấm nút: Điều hòa sẽ bật máy nén và phả ra hơi lạnh.
- Bạn chĩa vào **Chiếc quạt máy** và bấm nút: Quạt sẽ quay cánh tạo gió.

> **Bạn (người bấm nút)** chỉ cần biết duy nhất một hành động: **Bấm nút Power**. Bạn không cần học 3 cách bấm khác nhau, và không cần quan tâm chiếc TV hay máy lạnh hoạt động bo mạch bên trong thế nào. Mỗi thiết bị tự biết cách phản ứng phù hợp nhất!
> 
> Trong lập trình, đó chính là **Tính Đa Hình**: Bạn chỉ cần gọi chung một tên phương thức (ví dụ: `.xu_ly()`), và từng đối tượng cụ thể sẽ tự biết mình phải chạy code gì!

---

### 3.2. So Sánh: Nỗi Khổ Khi KHÔNG Dùng Đa Hình vs Lợi Ích Tuyệt Vời Khi CÓ Đa Hình

Giả sử bạn đang xây dựng tính năng thanh toán đơn hàng cho một trang thương mại điện tử:

#### ❌ Cách 1: Khi KHÔNG có Đa hình (Viết một đống `if-elif` ác mộng)
```python
def thanh_toan_hoa_don(phuong_thuc, thong_tin, so_tien):
    if phuong_thuc == "the_tin_dung":
        # Xác thực thẻ Visa, mã CVV...
        print(f"Quẹt thẻ {thong_tin['so_the']} trừ {so_tien:,.0f} VND")
    elif phuong_thuc == "momo":
        # Gọi API MoMo, quét mã QR...
        print(f"Ví MoMo {thong_tin['sdt']} trừ {so_tien:,.0f} VND")
    elif phuong_thuc == "chuyen_khoan":
        # Tạo mã VietQR...
        print(f"Chuyển khoản tài khoản {thong_tin['stk']} trừ {so_tien:,.0f} VND")
    # ⚠️ NGUY HIỂM: Ngày mai sếp yêu cầu thêm Apple Pay, ZaloPay, ShopeePay...
    # Bạn lại phải mở hàm này ra, viết thêm 10 câu elif nữa!
    # Code càng ngày càng dài dòng, phình to và rất dễ làm hỏng code cũ!
```

#### ✅ Cách 2: KHI CÓ Đa hình (Code ngắn gọn, sạch sẽ, không bao giờ phải sửa lại)
Tất cả các cổng thanh toán đều cam kết có chung một phương thức: `.xu_ly_giao_dich(so_tien)`.

```python
# Hàm thanh toán của hệ thống BÂY GIỜ CHỈ CẦN ĐÚNG 2 DÒNG:
def thanh_toan_hoa_don(cong_thanh_toan, tong_tien: float) -> str:
    # Bất kể cong_thanh_toan là Thẻ, Ví hay gì đi nữa, chỉ cần gọi hàm này:
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)
```

```mermaid
flowchart TD
    A["thanh_toan_hoa_don(cong_thanh_toan, 500k)"] --> B["Gọi: cong_thanh_toan.xu_ly_giao_dich(500k)"]
    B -->|"Nếu là ThanhToanTheTinDung"| C["💳 Quẹt thẻ VISA, trừ 500.000 VND"]
    B -->|"Nếu là ThanhToanViDienTu"| D["📱 Trừ ví điện tử MoMo 500.000 VND"]
    B -->|"Nếu là ApplePay (sau này thêm)"| E["🍎 Xác thực FaceID, trừ 500.000 VND"]
```

> **Lợi ích to lớn**: Sau này công ty có mở rộng thêm 100 cổng thanh toán mới (Apple Pay, PayPal, Tiền điện tử...), bạn **chỉ việc tạo thêm Class mới**. Bạn **hoàn toàn không cần đụng vào hay sửa đổi một chữ nào trong hàm `thanh_toan_hoa_don` cũ**! (Đây chính là nguyên lý Open/Closed cốt lõi trong kiến trúc phần mềm chuyên nghiệp).

---

### 3.3. Hai Cách Hiện Thực Đa Hình Trong Python

Trong lập trình Python, bạn sẽ gặp 2 kiểu Đa hình:

#### Cách 1: Đa hình qua Kế thừa (Inheritance-based Polymorphism)
Các lớp con cùng kế thừa một **Lớp Trừu Tượng Cha (ABC)** và ghi đè (`override`) lại phương thức của cha:

```python
from abc import ABC, abstractmethod

class DongVat(ABC):
    @abstractmethod
    def phat_tieng_keu(self) -> str:
        """Hợp đồng: Mọi con vật đều phải biết kêu."""
        pass

class Cho(DongVat):
    def phat_tieng_keu(self) -> str:
        return "Gâu gâu! 🐕"

class Meo(DongVat):
    def phat_tieng_keu(self) -> str:
        return "Meo meo! 🐈"

# Hàm đa hình nhận bất kỳ con vật nào thuộc họ DongVat:
def nghe_tieng_keu(con_vat: DongVat) -> None:
    print(con_vat.phat_tieng_keu())

nghe_tieng_keu(Cho()) # Output: Gâu gâu! 🐕
nghe_tieng_keu(Meo()) # Output: Meo meo! 🐈
```

---

#### Cách 2: Triết Lý "Duck Typing" (Đặc sản tạo nên sức mạnh Python)

Ở các ngôn ngữ như Java hay C++, hai đối tượng muốn đa hình được với nhau **bắt buộc phải cùng gia phả, cùng kế thừa một Lớp Cha**.

Nhưng Python có triết lý cực kỳ linh hoạt và thực dụng mang tên **Duck Typing (Đa hình kiểu vịt)**:
> *"If it walks like a duck and quacks like a duck, it is a duck."*  
> *(Nếu nó đi như con vịt và kêu như con vịt, thì đối với tôi nó chính là con vịt!)*

**Ý nghĩa thực tế:**
Python **không quan tâm** đối tượng sinh ra từ class cha nào, có "giấy khai sinh" hay gia phả gì hay không. Python **chỉ quan tâm tại thời điểm gọi hàm, đối tượng đó CÓ PHƯƠNG THỨC ĐÓ HAY KHÔNG**:

```python
# Con Robot này KHÔNG HỀ kế thừa từ DongVat!
class RobotDoChoi:
    def phat_tieng_keu(self) -> str:
        return "Bíp bíp! Tôi là robot đồ chơi! 🤖"

# Nhưng vì nó CÓ hàm .phat_tieng_keu(), đưa vào hàm nghe_tieng_keu() VẪN CHẠY HOÀN HẢO!
robot = RobotDoChoi()
nghe_tieng_keu(robot) # Output: Bíp bíp! Tôi là robot đồ chơi! 🤖
```

> [!TIP]
> **Tóm tắt cốt lõi cho người mới**:
> - **Đa hình** = Cùng một lời gọi hàm, nhưng các đối tượng khác nhau tự chạy theo cách riêng của mình.
> - **Duck Typing** = Python không cần xét gia phả lớp cha. Hễ có hàm đúng tên là chạy được ngay!

---

### 3.4. Cạm Bẫy Người Mới: `isinstance()` vs `type()` và `issubclass()`

Người mới học OOP rất hay dùng `type(obj) is LopCha` để kiểm tra kiểu đối tượng. Đây là một sai lầm nghiêm trọng phá vỡ hoàn toàn tính Đa hình:

```python
class DongVat: pass
class Cho(DongVat): pass

c = Cho()

# ❌ SAI LẦM: Kiểm tra bằng type()
print(type(c) is DongVat)  # False! (Vì type(c) chỉ đúng là Cho, bỏ qua quan hệ kế thừa)

# ✅ CHUẨN MỰC: Dùng isinstance()
print(isinstance(c, DongVat))  # True! (Tôn trọng quan hệ gia phả: Chó là một Động vật)

# ✅ Kiểm tra quan hệ giữa 2 Lớp với issubclass():
print(issubclass(Cho, DongVat))    # True
print(issubclass(DongVat, Cho))    # False
```

> [!WARNING]
> **Quy tắc vàng**: Không bao giờ dùng `type(obj) is Class` khi viết code hướng đối tượng. Luôn luôn dùng `isinstance(obj, Class)` để hỗ trợ tính đa hình của các lớp con!

---

## 🧬 4. Đa Kế Thừa (Multiple Inheritance) & Thứ Tự MRO

### 4.1. Đa kế thừa là gì?
Một lớp con có thể kế thừa từ **nhiều lớp cha cùng lúc**:
```python
class Loggable:
    def ghi_log(self, text):
        return f"[LOG]: {text}"

class ThanhToanThe:
    def xu_ly(self):
        return "Quẹt thẻ"

# Lớp DonHang vừa là ThanhToanThe, vừa có khả năng ghi_log!
class DonHang(ThanhToanThe, Loggable):
    pass
```

### 4.2. Vấn đề "Hình Thoi Tử Thần" (Diamond Problem)
Giả sử cả 2 lớp cha đều có một phương thức trùng tên `xu_ly()`. Vậy lớp con sẽ chạy phương thức của ai?

```
         [Lớp Cơ Sở: A]
             ▲     ▲
            /       \
   [Lớp B]            [Lớp C]  <-- Cả 2 cùng có hàm xu_ly()
            \       /
             ▼     ▼
          [Lớp Con: D]  <-- D gọi xu_ly() thì chạy của ai?
```

### 4.3. Lời giải của Python: Thuật toán C3 Linearization & thuộc tính `__mro__`
Python giải quyết vấn đề này bằng một thứ tự ưu tiên rõ ràng gọi là **MRO (Method Resolution Order)**:
1. Tìm trong chính lớp con trước.
2. Nếu không có, tìm sang Lớp Cha đầu tiên (từ trái qua phải trong dấu ngoặc đơn `class D(B, C)` ➔ tìm B trước, C sau).
3. Cuối cùng mới lên lớp cơ sở cao nhất (`object`).

Bạn có thể xem trực tiếp thứ tự ưu tiên này bằng cách in thuộc tính `.__mro__`:
```python
print(DonHang.__mro__)
# Output: (DonHang, ThanhToanTheTinDung, ThanhToan, ABC, Loggable, object)
# Giải thích: Vì ThanhToanTheTinDung kế thừa ThanhToan(ABC), thuật toán C3 Linearization
# đi hết nhánh cha đầu tiên (ThanhToanTheTinDung -> ThanhToan -> ABC) trước khi sang Loggable!
```

### 4.4. Cooperative Multiple Inheritance: Cách `super()` giải quyết Diamond Problem
Trong mô hình hình thoi (`ThietBi` → `MayIn`, `MayQuet` → `MayDaNang`), nếu bạn gọi thẳng `ThietBi.__init__(self, ...)` ở cả `MayIn` và `MayQuet`, hàm khởi tạo của `ThietBi` sẽ bị chạy **2 lần** (gây lãng phí hoặc lỗi ghi đè trạng thái).

Giải pháp chuẩn Python là **Cooperative `super()` kết hợp `**kwargs`**:
```python
class ThietBi:
    def __init__(self, ten: str, **kwargs):
        super().__init__(**kwargs)  # Chuyển tiếp phần dư lên object.__init__()
        self.ten = ten

class MayIn(ThietBi):
    def __init__(self, toc_do_in: int, **kwargs):
        super().__init__(**kwargs)  # Nhảy sang MayQuet (theo MRO), KHÔNG nhảy thẳng lên ThietBi!
        self.toc_do_in = toc_do_in

class MayQuet(ThietBi):
    def __init__(self, dpi: int, **kwargs):
        super().__init__(**kwargs)  # Lúc này mới lên ThietBi
        self.dpi = dpi

class MayDaNang(MayIn, MayQuet):
    def __init__(self, ten: str, toc_do_in: int, dpi: int):
        super().__init__(ten=ten, toc_do_in=toc_do_in, dpi=dpi)
```
Chuỗi MRO của `MayDaNang` là: `MayDaNang -> MayIn -> MayQuet -> ThietBi -> object`. Nhờ `super()`, `ThietBi.__init__` chỉ chạy **đúng 1 lần duy nhất**!

### 4.5. Mixin Pattern & Cạm bẫy xung đột MRO
- **Mixin Pattern**: Trong thực tế, đa kế thừa chủ yếu dùng để gắn thêm các "năng lực phụ" (như `Loggable`, `JsonSerializableMixin`, `TimestampMixin`) vào một lớp chính. Một lớp Mixin chuẩn thường không có `__init__` phức tạp và không dùng để tạo đối tượng độc lập.
- **Lỗi xung đột thứ tự MRO**: Nếu bạn tạo kế thừa mâu thuẫn thứ tự cha-con, Python sẽ chặn ngay lúc định nghĩa class với lỗi `TypeError: Cannot create a consistent method resolution order (MRO) for bases ...`. Lúc đó hãy kiểm tra lại thứ tự liệt kê trong dấu ngoặc đơn `class Con(...)`.

---

## 📥📤 5. Mã Nguồn Mẫu Chạy Thử Đầy Đủ (Kèm Đầu Vào / Đầu Ra)

Toàn bộ mã nguồn thực thi nằm trong tệp [02_ke_thua_va_da_hinh.py](02_ke_thua_va_da_hinh.py), minh họa cả Đa hình qua ABC, Duck Typing (`ThanhToanTienMat`), Đa kế thừa + MRO và `isinstance()` vs `type()`:

```python
# --- KHỐI 1: KHUNG HỢP ĐỒNG TRỪU TƯỢNG (ABC) ---
class ThanhToan(ABC):
    @abstractmethod
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        pass

# --- KHỐI 2: LỚP CON KẾ THỪA & LỚP ĐỘC LẬP (DUCK TYPING) ---
class ThanhToanTheTinDung(ThanhToan): ...
class ThanhToanViDienTu(ThanhToan): ...
class ThanhToanTienMat:  # KHÔNG kế thừa ThanhToan, nhưng vẫn có xu_ly_giao_dich()!
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Tiền Mặt] Thu ngân đã nhận đủ {so_tien:,.0f} VND tiền mặt tại quầy"

# --- KHỐI 3: ĐA KẾ THỪA ---
class DonHang(ThanhToanTheTinDung, Loggable): ...

# --- KHỐI 4: HÀM ĐA HÌNH ---
def thanh_toan_hoa_don(cong_thanh_toan: ThanhToan, tong_tien: float) -> str:
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)
```

### Kết quả hiển thị khi chạy `python 02_ke_thua_va_da_hinh.py`:
```text
--- 0. KẾ THỪA CƠ BẢN, OVERRIDING, SUPER() & NAME MANGLING ---
  * Thông tin mở rộng: Chủ TK: Nguyễn Văn A | Số dư: 50,000,000 VND | Lãi suất: 6.5%/năm
  * Kiểm tra tầm vực : Không truy cập trực tiếp được __ma_pin (Name Mangling)! Nhưng _so_du vẫn đọc được: 50,000,000

--- 1. TÍNH ĐA HÌNH (POLYMORPHISM) & DUCK TYPING ---
[Thẻ Visa/Mastercard **8899] Đã thanh toán 2,500,000 VND
[Ví Điện Tử (0987654321)] Đã trừ thành công 350,000 VND
[Tiền Mặt] Thu ngân đã nhận đủ 100,000 VND tiền mặt tại quầy

--- 2. ĐA KẾ THỪA VÀ MRO (METHOD RESOLUTION ORDER) ---
  * Xử lý giao dịch: [Thẻ Visa/Mastercard **3456] Đã thanh toán 1,200,000 VND
  * Ghi nhật ký: [AUDIT LOG]: Giao dịch hoàn tất
  * Thứ tự giải quyết phương thức (MRO) của DonHang:
     -> DonHang -> ThanhToanTheTinDung -> ThanhToan -> ABC -> Loggable -> object
  * Diamond Problem với Cooperative super() trên MayDaNang:
     -> Thiết bị: Canon MF244 | In: 27 trang/phút | Quét: 600 DPI
     -> Thứ tự __init__ đã chạy: ThietBi -> MayQuet -> MayIn -> MayDaNang
     -> MRO MayDaNang: MayDaNang -> MayIn -> MayQuet -> ThietBi -> object

--- 3. KIỂM TRA QUAN HỆ KIỂU: isinstance() VS type() VS issubclass() ---
  * type(phuong_thuc_1) is ThanhToan         : False (Bỏ qua kế thừa!)
  * isinstance(phuong_thuc_1, ThanhToan)     : True (Chuẩn mực đa hình!)
  * issubclass(ThanhToanTheTinDung, ThanhToan): True
  * issubclass(DonHang, Loggable)            : True
```

---

## ❓ 6. Câu Hỏi Thường Gặp Của Người Mới Bắt Đầu

### Câu 1: Em có thể bỏ qua `abc.ABC` và chỉ dùng kế thừa bình thường được không?
> **Trả lời:** Được! Nhưng bạn sẽ mất đi khả năng kiểm soát dự án. Khi làm việc nhóm với 10 lập trình viên khác, nếu không có `ABC`, ai đó sẽ viết thiếu hàm hoặc đặt tên hàm sai, dẫn đến việc ứng dụng chạy trên thực tế bị nổ lỗi sập nguồn giữa chừng.

### Câu 2: Trong hàm `super().__init__()`, tại sao không truyền `self` vào?
> **Trả lời:** Vì bản thân hàm `super()` đã tự động gắn con trỏ `self` của đối tượng hiện tại vào lớp cha rồi! Nếu bạn viết `super().__init__(self, ...)` thì sẽ bị lỗi truyền thừa tham số.

### Câu 3: Khi nào nên dùng Kế thừa (Inheritance) và khi nào dùng Kết hợp (Composition)?
> **Trả lời:** Hãy dùng quy tắc "IS-A" (Là một) vs "HAS-A" (Có một):
> - **Kế thừa (IS-A)**: Khi lớp con thực sự là một dạng đặc biệt của lớp cha (ví dụ: Chó *là một* Động vật, Giám đốc *là một* Nhân viên).
> - **Kết hợp (HAS-A)**: Khi đối tượng này sở hữu hoặc sử dụng đối tượng khác (ví dụ: Chiếc xe *có một* Động cơ, Điện thoại *có một* Pin).
> - Triết lý thiết kế hiện đại luôn khuyên: *"Ưu tiên Composition hơn Inheritance"* (Favor composition over inheritance) để tránh tạo ra các cây phả hệ kế thừa quá sâu và cứng nhắc!

---

## 📝 7. Bài Tập Thực Hành Tự Luyện

### Bài 1: Kế thừa và `super()` cho hệ thống Nhân sự
Tạo lớp cha `NhanVien(ten, luong_co_ban)` có phương thức `tinh_luong()`. Tạo lớp con `QuanLy(ten, luong_co_ban, phu_cap)` kế thừa `NhanVien`, dùng `super().__init__()` và ghi đè `tinh_luong()` trả về `luong_co_ban + phu_cap`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class NhanVien:
    def __init__(self, ten: str, luong_co_ban: float) -> None:
        self.ten = ten
        self.luong_co_ban = luong_co_ban

    def tinh_luong(self) -> float:
        return self.luong_co_ban

class QuanLy(NhanVien):
    def __init__(self, ten: str, luong_co_ban: float, phu_cap: float) -> None:
        super().__init__(ten, luong_co_ban)
        self.phu_cap = phu_cap

    def tinh_luong(self) -> float:
        return super().tinh_luong() + self.phu_cap

ds: list[NhanVien] = [NhanVien("An", 15_000_000), QuanLy("Bình", 20_000_000, 5_000_000)]
for nv in ds:
    print(f"{nv.ten}: {nv.tinh_luong():,.0f} VND")
```
</details>

### Bài 2: Lớp trừu tượng `ThongBao` và Đa hình
Tạo lớp trừu tượng `ThongBao(ABC)` có `@abstractmethod def gui(self, tin: str) -> str`. Cài đặt 2 lớp con `Email` và `SMS`, sau đó viết hàm `phat_thong_bao(kenh: list[ThongBao], tin: str)` gửi tin qua mọi kênh.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from abc import ABC, abstractmethod

class ThongBao(ABC):
    @abstractmethod
    def gui(self, tin: str) -> str: ...

class Email(ThongBao):
    def gui(self, tin: str) -> str:
        return f"[Email] {tin}"

class SMS(ThongBao):
    def gui(self, tin: str) -> str:
        return f"[SMS] {tin}"

def phat_thong_bao(kenh: list[ThongBao], tin: str) -> None:
    for k in kenh:
        print(k.gui(tin))

phat_thong_bao([Email(), SMS()], "Đơn hàng đã giao!")
```
</details>

### Bài 3: Dự đoán và kiểm chứng MRO với Diamond Problem
Cho `class A: ...`, `class B(A): ...`, `class C(A): ...`, `class D(B, C): ...`. Nếu cả `B` và `C` đều định nghĩa phương thức `chao()`, hãy dự đoán `D().chao()` gọi của lớp nào và kiểm chứng bằng `D.__mro__`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class A:
    def chao(self) -> str: return "A"

class B(A):
    def chao(self) -> str: return "B"

class C(A):
    def chao(self) -> str: return "C"

class D(B, C):
    pass

print(D().chao())  # B (vì B đứng trước C trong D(B, C))
print([cls.__name__ for cls in D.__mro__])
# ['D', 'B', 'C', 'A', 'object']
```
</details>

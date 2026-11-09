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

### 1.1. Tại sao phải kế thừa?
Giả sử bạn có 3 loại cổng thanh toán: Thẻ Tín Dụng, Ví MoMo, Chuyển Khoản Ngân Hàng.  
Cả 3 loại này đều cần lưu: `ma_giao_dich`, `thoi_gian`, `so_tien`.  
Nếu không dùng kế thừa, bạn phải **sao chép (copy-paste)** 3 đoạn code giống hệt nhau vào 3 class. Khi cần sửa tên thuộc tính, bạn phải sửa ở cả 3 nơi ➔ Rất dễ sót lỗi.

**Giải pháp:** Gom các điểm chung vào **Lớp Cha (Base / Parent Class)**, để các **Lớp Con (Derived / Child Class)** tự động thừa hưởng.

```
       [Lớp Cha: ThanhToan]
           ▲          ▲
     kế thừa│          │kế thừa
           │          │
   [Lớp Con: The]  [Lớp Con: MoMo]
```

### 1.2. Mổ xẻ chi tiết hàm `super()`
Người mới học thường thắc mắc: *"Tại sao phải viết `super().__init__(...)`?"*

```python
class LopCha:
    def __init__(self, ten: str):
        self.ten = ten

class LopCon(LopCha):
    def __init__(self, ten: str, tuoi: int):
        # ❓ super() là gì?
        # super() trả về một đối tượng đại diện cho LỚP CHA.
        # Dòng dưới đây có nghĩa: "Hãy chạy hàm __init__ của Lớp Cha để gán self.ten = ten trước,
        # sau đó Lớp Con mới gán thêm self.tuoi = tuoi!"
        super().__init__(ten)
        self.tuoi = tuoi
```

> [!NOTE]
> **Nếu quên gọi `super().__init__()` thì sao?**  
> Đối tượng của Lớp Con sẽ **không được khởi tạo các thuộc tính của Lớp Cha**! Khi bạn gọi `obj.ten`, Python sẽ ném ra lỗi `AttributeError: 'LopCon' object has no attribute 'ten'`.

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

### 3.1. Phân tích dòng code số 51 trong bài:
```python
def thanh_toan_hoa_don(cong_thanh_toan: ThanhToan, tong_tien: float) -> str:
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)
```

Hãy nhìn vào tham số: `cong_thanh_toan: ThanhToan`.  
Hàm `thanh_toan_hoa_don` **không cần quan tâm** đối tượng truyền vào thực chất là Thẻ Visa, Ví MoMo, Tiền Mặt hay ZaloPay!  
Nó chỉ cần biết: Đối tượng này tuân thủ hợp đồng `ThanhToan`, nghĩa là **chắc chắn có phương thức `.xu_ly_giao_dich()`**.

```mermaid
graph TD
    A["thanh_toan_hoa_don(cong_thanh_toan, 500k)"] --> B{"Gọi: cong_thanh_toan.xu_ly_giao_dich(500k)"}
    B -->|Nếu là Thẻ Tín Dụng| C["Quẹt thẻ VISA ****8899 -> Trừ 500k"]
    B -->|Nếu là Ví MoMo| D["Quét mã QR 0987... -> Trừ 500k"]
```

### 3.2. Duck Typing (Đa hình kiểu vịt trong Python)
Trong Python:  
> *"If it walks like a duck and quacks like a duck, it is a duck."*  
> (Nếu một đối tượng biết đi như vịt và biết kêu như vịt, ta coi nó là con vịt).

Bạn thậm chí không cần cho class kế thừa từ `ThanhToan`. Chỉ cần bên trong class đó có hàm `xu_ly_giao_dich(so_tien)`, hàm `thanh_toan_hoa_don` vẫn chạy mượt mà không hề phàn nàn!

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
# Output: (DonHang, ThanhToanTheTinDung, Loggable, ThanhToan, ABC, object)
```

---

## 📥📤 5. Mã Nguồn Mẫu Chạy Thử Đầy Đủ (Kèm Giải Thích Từng Khối)

```python
# File: 02_ke_thua_va_da_hinh.py
from abc import ABC, abstractmethod


# --- KHỐI 1: KHUNG HỢP ĐỒNG TRỪU TƯỢNG (ABC) ---
class ThanhToan(ABC):
    @abstractmethod
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        """Bắt buộc mọi lớp con phải viết lại hàm này!"""
        pass


# --- KHỐI 2: CÁC LỚP CON THỰC THI HỢP ĐỒNG ---
class ThanhToanTheTinDung(ThanhToan):
    def __init__(self, so_the: str) -> None:
        self.so_the = so_the[-4:]  # Chỉ giữ 4 số cuối vì an toàn

    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Thẻ Visa/Mastercard **{self.so_the}] Đã thanh toán {so_tien:,.0f} VND"


class ThanhToanViDienTu(ThanhToan):
    def __init__(self, sdt: str) -> None:
        self.sdt = sdt

    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Ví MoMo/ZaloPay ({self.sdt})] Đã trừ thành công {so_tien:,.0f} VND"


# --- KHỐI 3: ĐA KẾ THỪA ---
class Loggable:
    def ghi_nhat_ky(self, noi_dung: str) -> str:
        return f"[AUDIT LOG]: {noi_dung}"


class DonHang(ThanhToanTheTinDung, Loggable):
    def __init__(self, ma_don: str, so_the: str) -> None:
        # super().__init__ sẽ gọi __init__ của lớp cha đầu tiên (ThanhToanTheTinDung)
        super().__init__(so_the)
        self.ma_don = ma_don


# --- KHỐI 4: HÀM ĐA HÌNH (DÒNG 51 TRỌNG TÂM) ---
def thanh_toan_hoa_don(cong_thanh_toan: ThanhToan, tong_tien: float) -> str:
    # Tại đây, đối tượng thuộc lớp nào sẽ tự động chạy hàm xu_ly_giao_dich của lớp đó!
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)


# --- CHẠY THỬ VÀ KIỂM TRA ĐẦU VÀO / ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO THỰC THI BÀI HỌC KẾ THỪA VÀ ĐA HÌNH")
    print("=" * 70)

    # 1. Chuẩn bị dữ liệu đầu vào (Input)
    visa = ThanhToanTheTinDung("4111222233338899")
    momo = ThanhToanViDienTu("0987654321")
    don_hang = DonHang("DH-9999", "5222333344445555")

    print("\n--- 1. MINH HỌA TÍNH ĐA HÌNH (POLYMORPHISM) ---")
    print("--- INPUT ---: Cùng gọi hàm thanh_toan_hoa_don() với 2 đối tượng khác nhau:")
    
    # Kết quả đầu ra (Output)
    print("--- OUTPUT ---:")
    ket_qua_visa = thanh_toan_hoa_don(visa, 1_500_000)
    ket_qua_momo = thanh_toan_hoa_don(momo, 250_000)
    print(f"  * {ket_qua_visa}")
    print(f"  * {ket_qua_momo}")

    print("\n--- 2. MINH HỌA ĐA KẾ THỪA VÀ MRO ---")
    print("--- INPUT ---: Đối tượng DonHang kế thừa cả ThanhToanTheTinDung và Loggable")
    print("--- OUTPUT ---:")
    print(f"  * Mã đơn: {don_hang.ma_don}")
    print(f"  * Hành động 1 (từ ThanhToanTheTinDung): {don_hang.xu_ly_giao_dich(800_000)}")
    print(f"  * Hành động 2 (từ Loggable)           : {don_hang.ghi_nhat_ky('Giao dịch hoàn tất')}")
    
    print("\n  * Thứ tự giải quyết phương thức (MRO) của DonHang:")
    for stt, cls in enumerate(DonHang.__mro__, start=1):
        print(f"     [{stt}] {cls.__name__}")
```

---

## ❓ 6. Câu Hỏi Thường Gặp Của Người Mới Bắt Đầu

### Câu 1: Em có thể bỏ qua `abc.ABC` và chỉ dùng kế thừa bình thường được không?
> **Trả lời:** Được! Nhưng bạn sẽ mất đi khả năng kiểm soát dự án. Khi làm việc nhóm với 10 lập trình viên khác, nếu không có `ABC`, ai đó sẽ viết thiếu hàm hoặc đặt tên hàm sai, dẫn đến việc ứng dụng chạy trên thực tế bị nổ lỗi sập nguồn giữa chừng.

### Câu 2: Trong hàm `super().__init__()`, tại sao không truyền `self` vào?
> **Trả lời:** Vì bản thân hàm `super()` đã tự động gắn con trỏ `self` của đối tượng hiện tại vào lớp cha rồi! Nếu bạn viết `super().__init__(self, ...)` thì sẽ bị lỗi truyền thừa tham số.

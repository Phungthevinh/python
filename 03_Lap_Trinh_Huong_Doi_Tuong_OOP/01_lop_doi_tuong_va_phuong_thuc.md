# 📘 BÀI 01: LỚP (CLASS), ĐỐI TƯỢNG (OBJECT), BIẾN SELF VÀ 3 LOẠI PHƯƠNG THỨC

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Bài học này sẽ giải tỏa mọi thắc mắc kinh điển của người mới học Python:
1. **`self` thực chất là gì và tại sao hàm nào trong class cũng bắt buộc phải có `self`?**
2. **Biến của Lớp (Class Attribute) khác gì Biến của Đối tượng (Instance Attribute)?**
3. **Phân biệt rạch ròi 3 loại phương thức:**
   - Phương thức thể hiện (Instance Method có `self`).
   - Phương thức lớp (`@classmethod` có `cls`).
   - Phương thức tĩnh (`@staticmethod` không có cả `self` lẫn `cls`).
4. **Cơ chế ẩn giấu dữ liệu (Encapsulation):** Biến Private với 2 dấu gạch dưới `__` (Name Mangling) và bộ điều khiển `@property` (Getter / Setter).

---

## 💡 1. Giải Mã Bí Ẩn: Biến `self` Là Gì?

### 1.1. Câu chuyện thẻ căn cước (ID Card)
Hãy tưởng tượng một lớp học có 40 học sinh:
- Tất cả đều là con người (thuộc Lớp `HocSinh`).
- Khi cô giáo gọi: *"Hãy đứng dậy giới thiệu tên của EM!"*
- Chữ **"EM"** ở đây chính là **`self`**!
  - Bạn An đứng dậy nói: *"Tên của tôi (self.ten) là An"*.
  - Bạn Bình đứng dậy nói: *"Tên của tôi (self.ten) là Bình"*.

### 1.2. Bên trong máy tính: Python chuyển đổi code như thế nào?
Khi bạn viết:
```python
xe1 = XeOTo("Toyota")
xe1.chay(60)
```
Python thực chất sẽ tự động dịch dòng đó thành:
```python
XeOTo.chay(xe1, 60)  # Truyền chính đối tượng xe1 vào vị trí tham số đầu tiên (self)!
```
> [!IMPORTANT]
> **Định nghĩa chuẩn xác:** `self` là một biến tham chiếu trỏ thẳng tới **vùng nhớ của chính đối tượng cụ thể đang thực hiện hành động đó**!

---

## 🏢 2. Biến Của Lớp (Class Attribute) vs Biến Của Đối Tượng (Instance Attribute)

Đây là điểm người mới cực kỳ hay nhầm:

```python
class TaiKhoanNganHang:
    # 1. BIẾN CỦA LỚP (Dùng chung cho toàn bộ hệ thống ngân hàng):
    lai_suat_nam = 0.05  # 5%/năm. Tất cả mọi người mở tài khoản đều có chung lãi suất này!
    tong_so_tai_khoan = 0

    def __init__(self, chu_tk: str, so_du_ban_dau: float):
        # 2. BIẾN CỦA ĐỐI TƯỢNG (Của riêng từng cá nhân):
        self.chu_tk = chu_tk      # Mỗi người một tên khác nhau
        self.so_du = so_du_ban_dau  # Mỗi người có số tiền trong ví khác nhau
        TaiKhoanNganHang.tong_so_tai_khoan += 1
```

```text
[Lớp TaiKhoanNganHang] ---> lai_suat_nam = 5% (DÙNG CHUNG)
       ▲
       ├── [Đối tượng 1: tk_an]   ---> chu_tk = "An",   so_du = 10 triệu
       └── [Đối tượng 2: tk_binh] ---> chu_tk = "Bình", so_du = 50 triệu
```

---

## ⚙️ 3. Phân Biệt 3 Loại Phương Thức Trong Python

Trong một Class chuyên nghiệp, bạn sẽ thấy 3 loại hàm khác nhau:

| Loại Phương Thức | Cú pháp khai báo | Tham số đầu tiên | Mục đích sử dụng đời thực |
| :--- | :---: | :---: | :--- |
| **1. Instance Method** (Phương thức thể hiện) | `def ham(self, ...):` | `self` | Thao tác trên dữ liệu của **riêng cá nhân đối tượng đó** (ví dụ: rút tiền từ ví của anh An). |
| **2. Class Method** (Phương thức lớp) | `@classmethod`<br>`def ham(cls, ...):` | `cls` (Class) | Thao tác trên dữ liệu **dùng chung của cả lớp** (ví dụ: Thống đốc đổi lãi suất toàn ngân hàng). |
| **3. Static Method** (Phương thức tĩnh) | `@staticmethod`<br>`def ham(...):` | Không có `self` hay `cls` | Hàm tiện ích độc lập, không cần đọc hay sửa dữ liệu của ai (ví dụ: Kiểm tra xem chuỗi số tài khoản có đúng 10 chữ số không). |

---

## 🛡️ 4. Bảo Vệ Dữ Liệu: Biến Private `__` và `@property`

### 4.1. Nguy cơ khi để dữ liệu công khai (Public):
```python
class TaiKhoan:
    def __init__(self, tien):
        self.so_du = tien

tk = TaiKhoan(1_000_000)
# Kẻ xấu hoặc lập trình viên bất cẩn có thể gán:
tk.so_du = -999_999_999  # ❌ Tiền biến thành số âm mà không hề có rào chắn nào ngăn chặn!
```

### 4.2. Kỹ thuật Private với 2 dấu gạch dưới `__` (Name Mangling):
Khi bạn đặt tên biến bắt đầu bằng `__so_du`:
- Python sẽ tự động đổi tên nó thành `_TaiKhoan__so_du`.
- Từ bên ngoài, không ai có thể gọi trực tiếp `tk.__so_du` được nữa!

### 4.3. Dùng `@property` và Setter làm cổng kiểm soát an ninh:
```python
class TaiKhoanAnToan:
    def __init__(self, tien):
        self.__so_du = max(0.0, tien)

    # 1. CỔNG ĐỌC (Getter): Cho phép xem số dư như một biến thông thường
    @property
    def so_du(self) -> float:
        return self.__so_du

    # 2. CỔNG GHI (Setter): Người gác cổng kiểm tra tính hợp lệ trước khi sửa
    @so_du.setter
    def so_du(self, gia_tri_moi: float):
        if gia_tri_moi < 0:
            raise ValueError("CẢNH BÁO: Số dư tài khoản không thể mang giá trị âm!")
        self.__so_du = gia_tri_moi
```

---

## 📥📤 5. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 01_lop_doi_tuong_va_phuong_thuc.py

class TaiKhoanNganHang:
    # Biến lớp dùng chung
    lai_suat_nam: float = 0.05
    tong_so_tk: int = 0

    def __init__(self, chu_tk: str, so_du_ban_dau: float = 0.0) -> None:
        self.chu_tk: str = chu_tk
        self.__so_du: float = max(0.0, so_du_ban_dau) # Biến private
        TaiKhoanNganHang.tong_so_tk += 1

    # --- PROPERTY GETTER & SETTER ---
    @property
    def so_du(self) -> float:
        return self.__so_du

    @so_du.setter
    def so_du(self, so_tien_moi: float) -> None:
        if so_tien_moi < 0:
            raise ValueError("Số dư không thể là số âm!")
        self.__so_du = so_tien_moi

    # --- 1. INSTANCE METHOD ---
    def gui_tien(self, so_tien: float) -> str:
        if so_tien <= 0:
            return "Số tiền gửi phải lớn hơn 0!"
        self.__so_du += so_tien
        return f"Nạp thành công {so_tien:,.0f} VND. Số dư mới: {self.__so_du:,.0f} VND"

    # --- 2. CLASS METHOD ---
    @classmethod
    def cap_nhat_lai_suat_toan_he_thong(cls, lai_suat_moi: float) -> str:
        cls.lai_suat_nam = lai_suat_moi
        return f"Lãi suất toàn ngân hàng đã đổi thành: {cls.lai_suat_nam * 100}%/năm"

    # --- 3. STATIC METHOD ---
    @staticmethod
    def kiem_tra_stk_hop_le(stk: str) -> bool:
        # Kiểm tra xem STK có toàn chữ số và dài từ 8 ký tự trở lên không
        return stk.isdigit() and len(stk) >= 8


# --- THỰC THI CHƯƠNG TRÌNH VÀ KIỂM TRA ĐẦU VÀO / ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 01: LỚP, ĐỐI TƯỢNG VÀ 3 LOẠI PHƯƠNG THỨC")
    print("=" * 70)

    # 1. Khởi tạo đối tượng
    tk = TaiKhoanNganHang("Nguyễn Văn Minh", 1_000_000.0)
    print("\n--- 1. KHỞI TẠO ĐỐI TƯỢNG VÀ TRUY CẬP @PROPERTY ---")
    print(f"--- INPUT --- : Khởi tạo tài khoản cho 'Nguyễn Văn Minh' với 1,000,000 VND")
    print(f"--- OUTPUT ---: Chủ tài khoản: {tk.chu_tk} | Số dư đọc qua property: {tk.so_du:,.0f} VND")

    # 2. Gọi Instance Method
    print("\n--- 2. PHƯƠNG THỨC THỂ HIỆN (INSTANCE METHOD) ---")
    print("--- INPUT --- : Nạp thêm 500,000 VND qua hàm gui_tien()")
    phan_hoi = tk.gui_tien(500_000.0)
    print(f"--- OUTPUT ---: {phan_hoi}")

    # 3. Gọi Class Method
    print("\n--- 3. PHƯƠNG THỨC LỚP (@CLASSMETHOD) ---")
    print("--- INPUT --- : Đổi lãi suất thành 6.5%/năm qua TaiKhoanNganHang.cap_nhat_lai_suat_toan_he_thong(0.065)")
    thong_bao = TaiKhoanNganHang.cap_nhat_lai_suat_toan_he_thong(0.065)
    print(f"--- OUTPUT ---: {thong_bao}")

    # 4. Gọi Static Method
    print("\n--- 4. PHƯƠNG THỨC TĨNH (@STATICMETHOD) ---")
    stk_dung = "0123456789"
    stk_sai = "ABC1234"
    print(f"--- INPUT --- : Kiểm tra 2 số tài khoản: '{stk_dung}' và '{stk_sai}'")
    print(f"--- OUTPUT ---:")
    print(f"  * STK '{stk_dung}' có hợp lệ không? {TaiKhoanNganHang.kiem_tra_stk_hop_le(stk_dung)}")
    print(f"  * STK '{stk_sai}' có hợp lệ không? {TaiKhoanNganHang.kiem_tra_stk_hop_le(stk_sai)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

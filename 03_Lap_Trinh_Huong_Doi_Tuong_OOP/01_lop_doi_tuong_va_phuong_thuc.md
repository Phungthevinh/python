# 📘 BÀI 01: LỚP (CLASS), ĐỐI TƯỢNG (OBJECT), HÀM KHỞI TẠO `__init__` VÀ BIẾN `self`

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Bài học này sẽ giải tỏa tận gốc 5 thắc mắc lớn nhất của bất kỳ ai bắt đầu học lập trình hướng đối tượng (OOP) trong Python:
1. **`__init__` là gì? Tại sao lại cần nó, khi nào nó chạy và nó làm được những gì?**
2. **`self` thực chất là gì và tại sao hàm nào trong class cũng bắt buộc phải có `self`?**
3. **Biến của Lớp (Class Attribute) khác gì Biến của Đối tượng (Instance Attribute)?**
4. **Phân biệt rạch ròi 3 loại phương thức:**
   - Phương thức thể hiện (Instance Method có `self`).
   - Phương thức lớp (`@classmethod` có `cls`).
   - Phương thức tĩnh (`@staticmethod` không có cả `self` lẫn `cls`).
5. **Cơ chế ẩn giấu dữ liệu (Encapsulation):** Biến Private với 2 dấu gạch dưới `__` (Name Mangling) và bộ điều khiển `@property` (Getter / Setter).

---

## 🍼 1. Giải Mã Toàn Tập Về `__init__` - Giấy Khai Sinh Cho Đối Tượng

### 1.1. `__init__` là gì và tại sao chúng ta phải cần nó?
- **`__init__`** là viết tắt của từ tiếng Anh **`Initialization`** (nghĩa là **Khởi tạo**). Trong C++, Java, C#, nó tương ứng với **Constructor** (Hàm khởi tạo).
- **Ý nghĩa đời thực**: Khi một em bé chào đời, gia đình sẽ làm **giấy khai sinh** ghi ngay tên, ngày sinh, giới tính. Trong Python, mỗi khi một đối tượng mới được "sinh ra" từ `class`, `__init__` là hàm **tự động chạy ngay lập tức** để nạp thông số ban đầu cho đối tượng đó.

**Hãy xem sự khác biệt giữa KHÔNG dùng `__init__` và CÓ dùng `__init__`:**

```python
# ❌ CÁCH 1: KHÔNG DÙNG __init__ (Rườm rà, dễ quên, thiếu nhất quán)
class HocSinhThoSo:
    pass

hs1 = HocSinhThoSo()
hs1.ten = "An"
hs1.diem = 9.5

hs2 = HocSinhThoSo()
hs2.ten = "Bình"
# Quên gán hs2.diem -> Lúc sau gọi print(hs2.diem) sẽ bị sập lỗi AttributeError!
```

```python
# ✅ CÁCH 2: DÙNG __init__ (Gọn 1 dòng, bắt buộc đủ thông tin ngay từ đầu)
class HocSinh:
    def __init__(self, ten: str, diem: float):
        self.ten = ten
        self.diem = diem

hs1 = HocSinh("An", 9.5)    # Nhanh, gọn, đủ cả ten và diem ngay lập tức
hs2 = HocSinh("Bình", 8.0)  # Nếu quên truyền điểm -> Python báo lỗi nhắc ngay từ lúc tạo!
```

### 1.2. Tại sao lại có 2 dấu gạch dưới ở hai bên `__`?
- Các hàm có 2 dấu gạch dưới ở đầu và cuối như `__init__`, `__str__`, `__len__` được gọi là **Dunder Methods** (viết tắt của *Double Underscore*) hoặc **Magic Methods** (Phương thức ma thuật).
- **Quy ước của Python**: 2 dấu gạch dưới đánh dấu đây là hàm đặc biệt của hệ thống. **Bạn không tự gọi `tk.__init__()`**, mà Python sẽ **tự động kích hoạt ngầm** ngay khi bạn viết `TaiKhoan(...)`.

### 1.3. Cơ chế hoạt động ngầm & Đường đi của tham số:
Khi bạn viết một dòng lệnh tạo đối tượng:
```python
tk = TaiKhoan("Nguyễn Văn An", 1_000_000)
```
Python âm thầm chạy 2 bước liên tiếp trong RAM:
```text
Bước 1: Hàm ẩn __new__ xây dựng một "ngôi nhà trống" (cấp phát ô nhớ cho đối tượng mới).
Bước 2: Python TỰ ĐỘNG gọi __init__ để "lắp đặt nội thất" (nạp dữ liệu) vào ngôi nhà đó:
        TaiKhoan.__init__(tk, "Nguyễn Văn An", 1_000_000)
                           │        │               │
                           ▼        ▼               ▼
        def __init__(    self,    chu_tk,        so_du   ):
```

```text
[Gọi: tk = TaiKhoan("An", 1_000_000)]
              │
              ▼
    [1. __new__ tạo ô nhớ trống]
              │
              ▼
    [2. Tự động gọi __init__] ───> self.chu_tk = "An"
                                   self.so_du = 1_000_000
              │
              ▼
    [Trả về đối tượng `tk` hoàn chỉnh sẵn sàng sử dụng!]
```

> [!NOTE]
> **Phân biệt nhanh `__new__` và `__init__`:** `__new__` là người **tạo ra** đối tượng trống, còn `__init__` là người **khởi tạo giá trị ban đầu** cho đối tượng vừa tạo đó. Vì đối tượng đã được tạo từ trước khi vào `__init__`, nên `__init__` **không bao giờ `return`** ra đối tượng nữa.

### 1.4. Các kiểu viết `__init__` thường gặp & Những việc làm được bên trong nó:

#### a) 3 kiểu truyền tham số phổ biến:
1. **Không cần truyền tham số từ bên ngoài** (mọi đối tượng mới đều có trạng thái ban đầu giống nhau):
   ```python
   class DongHoBamGio:
       def __init__(self):
           self.so_giay = 0       # Tự đặt mặc định bằng 0
           self.dang_chay = False

   dh = DongHoBamGio()            # Không cần truyền gì vào ()
   ```
2. **Có tham số bắt buộc & tham số mặc định**:
   ```python
   class TaiKhoan:
       def __init__(self, chu_tk: str, so_du_ban_dau: float = 0.0):
           self.chu_tk = chu_tk
           self.so_du = so_du_ban_dau

   tk1 = TaiKhoan("An", 500_000)              # Truyền đủ theo thứ tự (Positional)
   tk2 = TaiKhoan("Bình")                     # Dùng mặc định: so_du = 0.0
   tk3 = TaiKhoan(so_du_ban_dau=200_000, chu_tk="Chi")  # Truyền theo tên tham số (Keyword)
   ```
3. **Không viết `__init__` trong class**:
   - Python tự dùng một `__init__` rỗng mặc định. Bạn vẫn tạo được đối tượng bằng `TenClass()`, nhưng đối tượng đó sẽ chưa có sẵn thuộc tính nào bên trong.

#### b) `__init__` không chỉ dùng để gán `self.x = x`!
Bạn có thể chạy bất kỳ logic hợp lệ nào trong `__init__` để chuẩn bị cho đối tượng:
- **Kiểm tra dữ liệu đầu vào (Validation)**: Chặn ngay dữ liệu sai trước khi đối tượng được sinh ra.
- **Tự tính toán / tạo thêm thuộc tính phụ**: Dựa vào đầu vào để tính sẵn kết quả hoặc khởi tạo danh sách rỗng riêng.

```python
class SanPham:
    def __init__(self, ten: str, gia_goc: float, giam_gia: float = 0.0):
        # 1. Kiểm tra dữ liệu hợp lệ ngay lúc khởi tạo
        if not ten.strip():
            raise ValueError("Tên sản phẩm không được để trống!")
        if gia_goc < 0:
            raise ValueError("Giá gốc không thể âm!")

        # 2. Lưu thông tin gốc
        self.ten = ten.strip()
        self.gia_goc = gia_goc

        # 3. Tự tính thuộc tính mới từ dữ liệu đầu vào
        self.gia_ban = gia_goc * (1 - giam_gia)

        # 4. Tạo thuộc tính khởi đầu không cần người dùng truyền vào
        self.lich_su_gia: list[float] = [self.gia_ban]

sp = SanPham("  Bàn phím cơ  ", 1_000_000, giam_gia=0.1)
print(sp.ten)          # "Bàn phím cơ"
print(sp.gia_ban)      # 900000.0
print(sp.lich_su_gia)  # [900000.0]
```

### 1.5. Năm Quy Tắc Vàng & Cạm Bẫy Về `__init__`:
1. **Tham số đầu tiên luôn là `self`**: Đại diện cho chính đối tượng vừa được cấp phát.
2. **Không bao giờ dùng `return` trả về giá trị**: `__init__` luôn trả về `None`. Nếu cố tình viết `return self.ten` hoặc `return True`, Python báo lỗi ngay: `TypeError: __init__() should return None`.
3. **Truyền đúng số lượng tham số bắt buộc**: Nếu định nghĩa `def __init__(self, ten, tuoi):` mà chỉ gọi `HocSinh("An")` (thiếu `tuoi`), Python báo lỗi `TypeError: HocSinh.__init__() missing 1 required positional argument: 'tuoi'`.
4. **Tránh đặt giá trị mặc định là `list` hoặc `dict` rỗng (`mon_hoc=[]`)**:
   - ❌ **Sai:** `def __init__(self, mon_hoc=[]): self.mon_hoc = mon_hoc` ➔ Mọi đối tượng tạo ra sẽ **dùng chung một cái list** trong RAM! Sửa của người này làm hỏng của người kia.
   - ✅ **Đúng:** Dùng `None` làm mặc định rồi tạo mới bên trong `__init__`:
     ```python
     def __init__(self, mon_hoc: list[str] | None = None):
         self.mon_hoc = list(mon_hoc) if mon_hoc is not None else []
     ```
5. **Mở rộng khi học Kế thừa (Bài 02)**: Khi một lớp con kế thừa lớp cha, bên trong `__init__` của lớp con thường gọi `super().__init__(...)` để tái sử dụng phần khởi tạo của lớp cha.

---

## 💡 2. Giải Mã Bí Ẩn: Biến `self` Là Gì? (Góc Nhìn Người Mới Tinh)

Nếu bạn mới học OOP và nhìn thấy `self` xuất hiện khắp nơi mà không hiểu nó từ đâu chui ra, hãy đi qua đúng **3 câu hỏi cốt lõi** dưới đây — mọi sự mơ hồ sẽ biến mất ngay lập tức.

### 2.1. Tại sao phải có `self`? (Ẩn dụ: 1 bản thiết kế, nhiều ngôi nhà)
Một `class HocSinh` giống như **1 bản vẽ khuôn đúc**, từ đó bạn tạo ra rất nhiều học sinh khác nhau: `hs1` ("An"), `hs2` ("Bình").
Khi bạn ra lệnh `hs1.gioi_thieu()`, làm sao hàm `gioi_thieu` biết phải đọc tên của **An** chứ không phải của **Bình**?
➔ Phải có một biến đứng ra đại diện cho **"chính đối tượng vừa bấm nút gọi hàm"**. Biến đại diện đó chính là **`self`** (tiếng Anh nghĩa là *chính bản thân mình*).

- Khi `hs1` gọi hàm ➔ bên trong hàm, `self` chính là `hs1`.
- Khi `hs2` gọi hàm ➔ bên trong hàm, `self` chính là `hs2`.

### 2.2. Tại sao định nghĩa `def gioi_thieu(self):` có `self`, nhưng lúc gọi `hs1.gioi_thieu()` lại để ngoặc trống `()`?
Đây là điều khiến 99% người mới bối rối nhất! Thực chất bạn **có truyền `self`**, nhưng **Python truyền ngầm hộ bạn**:

```python
class HocSinh:
    def __init__(self, ten: str, diem: float):
        self.ten = ten
        self.diem = diem

    def gioi_thieu(self):
        print(f"Xin chào, mình là {self.ten}, điểm: {self.diem}")

hs1 = HocSinh("An", 9.5)
hs2 = HocSinh("Bình", 7.0)

# Bạn viết ngắn gọn:
hs1.gioi_thieu()
# Thực chất Python tự động dịch ngầm thành:
HocSinh.gioi_thieu(hs1)   # <-- Python tự nhét `hs1` vào tham số `self`!

# Tương tự với hs2:
hs2.gioi_thieu()
# Python tự dịch thành:
HocSinh.gioi_thieu(hs2)   # <-- Lúc này `self` là `hs2`!
```

> [!TIP]
> **Mẹo nhớ siêu nhanh:** Cứ thấy dấu chấm `doi_tuong.ten_ham(...)`, hãy tưởng tượng Python đang **bế nguyên `doi_tuong` đặt vào vị trí đầu tiên (`self`)** của hàm đó.

### 2.3. Tại sao phải viết `self.ten = ten`? Không viết `self.` được không?
Hãy phân biệt rõ 2 thứ có tên giống nhau nhưng "tuổi thọ" hoàn toàn khác nhau:
- **`ten`** (không có `self.`): Là **biến tạm** (tham số) được truyền vào hàm `__init__`. Ngay khi hàm `__init__` chạy xong, biến `ten` sẽ **biến mất khỏi bộ nhớ**.
- **`self.ten`** (có `self.`): Là **ngăn tủ riêng gắn trên người đối tượng**. Dòng `self.ten = ten` nghĩa là: *"Lấy giá trị tạm `ten` vừa nhận được, cất vào ngăn tủ riêng của chính đối tượng `self` này để giữ lại dùng lâu dài"*.

Nhờ có `self.ten`, sau này khi bạn gọi `hs1.gioi_thieu()` hay `print(hs1.ten)`, dữ liệu `"An"` vẫn nằm nguyên đó để đọc ra. Nếu không có `self.`, đối tượng `hs1` sẽ "mất trí nhớ" ngay sau khi khởi tạo!

### 2.4. 3 lỗi & thắc mắc kinh điển của người mới về `self`:
1. **Quên viết `self` trong danh sách tham số hàm (`def gioi_thieu():`)**:
   - Khi gọi `hs1.gioi_thieu()`, Python vẫn tự nhét `hs1` vào hàm, nhưng hàm không có tham số nào để hứng ➔ báo lỗi ngay:
     `TypeError: HocSinh.gioi_thieu() takes 0 positional arguments but 1 was given` *(Hàm nhận 0 tham số nhưng lại bị truyền vào 1)*.
2. **Quên viết `self.` khi dùng biến bên trong hàm khác (`print(ten)` thay vì `print(self.ten)`)**:
   - Python đi tìm biến cục bộ tên `ten` trong hàm đó và không thấy ➔ báo lỗi: `NameError: name 'ten' is not defined`.
3. **`self` có phải là từ khóa bắt buộc của Python không?**
   - Về mặt kỹ thuật thì **không** (bạn viết `def gioi_thieu(toi):` code vẫn chạy). Nhưng **100% lập trình viên Python đều dùng `self`** theo chuẩn PEP 8 — đừng bao giờ đổi tên khác để tránh gây rối cho người đọc code.

> [!IMPORTANT]
> **Tóm gọn trong 1 câu:** `self` chính là **bản thân đối tượng đang gọi hàm** (`hs1` hoặc `hs2`), được Python tự động truyền ngầm vào tham số đầu tiên để hàm biết mình đang đọc và sửa dữ liệu của **ai**.

---

## 🏢 3. Biến Của Lớp (Class Attribute) vs Biến Của Đối Tượng (Instance Attribute)

Đây là điểm người mới cực kỳ hay nhầm:

```python
class TaiKhoanNganHang:
    # 1. BIẾN CỦA LỚP (Dùng chung cho toàn bộ hệ thống ngân hàng):
    lai_suat_nam = 0.05  # 5%/năm. Tất cả mọi người mở tài khoản đều có chung lãi suất này!
    tong_so_tai_khoan = 0

    def __init__(self, chu_tk: str, so_du_ban_dau: float):
        # 2. BIẾN CỦA ĐỐI TƯỢNG (Của riêng từng cá nhân, được gán trong __init__):
        self.chu_tk = chu_tk        # Mỗi người một tên khác nhau
        self.so_du = so_du_ban_dau  # Mỗi người có số tiền trong ví khác nhau
        TaiKhoanNganHang.tong_so_tai_khoan += 1
```

```text
[Lớp TaiKhoanNganHang] ---> lai_suat_nam = 5% (DÙNG CHUNG TOÀN HỆ THỐNG)
       ▲
       ├── [Đối tượng 1: tk_an]   ---> chu_tk = "An",   so_du = 10 triệu
       └── [Đối tượng 2: tk_binh] ---> chu_tk = "Bình", so_du = 50 triệu
```

**Cách gọi và truy cập từ bên ngoài:**
```python
tk_an = TaiKhoanNganHang("An", 10_000_000)

# 1. Truy cập thuộc tính của RIÊNG đối tượng (qua biến đối tượng):
print(tk_an.chu_tk)                    # ✅ "An"
print(tk_an.so_du)                     # ✅ 10000000

# 2. Truy cập thuộc tính DÙNG CHUNG của cả lớp (qua tên Class hoặc đối tượng):
print(TaiKhoanNganHang.lai_suat_nam)   # ✅ 0.05
print(tk_an.lai_suat_nam)              # ✅ 0.05 (tìm trên tk_an không có -> tự tìm lên Class)

# ❌ LỖI HAY GẶP: Gọi thuộc tính cá nhân trực tiếp qua tên Class:
# print(TaiKhoanNganHang.chu_tk)       # AttributeError! Khuôn đúc ngân hàng không có tên chủ tài khoản!
```

---

## ⚙️ 4. Phân Biệt 3 Loại Phương Thức Trong Python

Trong một Class chuyên nghiệp, bạn sẽ thấy 3 loại hàm khác nhau:

| Loại Phương Thức | Cú pháp khai báo | Tham số đầu tiên | Mục đích sử dụng đời thực |
| :--- | :---: | :---: | :--- |
| **1. Instance Method** (Phương thức thể hiện) | `def ham(self, ...):` | `self` | Thao tác trên dữ liệu của **riêng cá nhân đối tượng đó** (ví dụ: rút tiền từ ví của anh An). |
| **2. Class Method** (Phương thức lớp) | `@classmethod`<br>`def ham(cls, ...):` | `cls` (Class) | Thao tác trên dữ liệu **dùng chung của cả lớp** (ví dụ: Thống đốc đổi lãi suất toàn ngân hàng). |
| **3. Static Method** (Phương thức tĩnh) | `@staticmethod`<br>`def ham(...):` | Không có `self` hay `cls` | Hàm tiện ích độc lập, không cần đọc hay sửa dữ liệu của ai (ví dụ: Kiểm tra xem chuỗi số tài khoản có đúng định dạng số không). |

**Ví dụ cách viết và cách gọi từng loại từ bên ngoài:**
```python
class TaiKhoan:
    lai_suat = 0.05

    def __init__(self, chu_tk: str):
        self.chu_tk = chu_tk

    # 1. Instance Method: gọi qua đối tượng -> tk.in_ten()
    def in_ten(self):
        print(f"Chủ tài khoản: {self.chu_tk}")

    # 2. Class Method: gọi qua tên Class -> TaiKhoan.doi_lai_suat(0.06)
    @classmethod
    def doi_lai_suat(cls, muc_moi: float):
        cls.lai_suat = muc_moi

    # 3. Static Method: gọi qua tên Class hoặc đối tượng -> TaiKhoan.kiem_tra_ten("An")
    @staticmethod
    def kiem_tra_ten(ten: str) -> bool:
        return len(ten.strip()) > 0

tk = TaiKhoan("An")
tk.in_ten()                        # ✅ Phải có dấu ngoặc () để chạy hàm -> "Chủ tài khoản: An"
TaiKhoan.doi_lai_suat(0.06)        # ✅ Đổi lãi suất chung toàn lớp
print(TaiKhoan.kiem_tra_ten("An")) # ✅ True
```

> [!TIP]
> **Mở rộng:** Nếu bạn muốn gọi **như thuộc tính** (không cần dấu `()`, ví dụ `tk.so_du`) nhưng bên trong vẫn chạy logic hàm, hãy dùng `@property` ở **Mục 5.4** bên dưới. Còn nếu muốn gõ `print(tk)` mà tự in ra tên thay vì địa chỉ ô nhớ, hãy xem magic method `__str__` ở **Bài 03**.

---

## 🛡️ 5. Tính Đóng Gói (Encapsulation): Phân Biệt Public, Protected `_`, Private `__` và `@property`

### 5.1. Ẩn dụ đời thực: Căn nhà của bạn
| Mức độ truy cập | Ký hiệu trong Python | Ẩn dụ đời thực | Ý nghĩa thực tế |
| :--- | :---: | :--- | :--- |
| **Public** (Công khai) | `self.ten` | **Sân trước nhà**: Ai đi ngang qua cũng nhìn thấy và bước vào được | Mặc định trong Python. Truy cập tự do từ bất cứ đâu (`obj.ten`). |
| **Protected** (Bảo vệ) | `self._so_du` (1 dấu `_`) | **Phòng khách**: Dành cho người trong nhà (lớp này và các lớp con kế thừa) | **Quy ước ngầm giữa các lập trình viên**: "Xin đừng chạm vào từ bên ngoài nếu không thực sự hiểu rõ!" (Python không cưỡng chế cấm). |
| **Private** (Riêng tư) | `self.__mat_khau` (2 dấu `__`) | **Két sắt trong phòng ngủ**: Chỉ chủ nhân mới có chìa khóa mở | **Cơ chế Name Mangling**: Python tự động đổi tên thành `_TenClass__mat_khau` để ngăn ngừa vô tình ghi đè hoặc truy cập ngoài. |

### 5.2. Nguy cơ khi để dữ liệu công khai (Public):
```python
class TaiKhoan:
    def __init__(self, tien):
        self.so_du = tien

tk = TaiKhoan(1_000_000)
# Kẻ xấu hoặc lập trình viên bất cẩn có thể gán:
tk.so_du = -999_999_999  # ❌ Tiền biến thành số âm mà không hề có rào chắn nào ngăn chặn!
```

### 5.3. Kỹ thuật Private với 2 dấu gạch dưới `__` (Name Mangling):
Khi bạn đặt tên biến bắt đầu bằng `__so_du`:
- Python sẽ tự động âm thầm đổi tên nó trong bộ nhớ thành `_TaiKhoan__so_du`.
- Từ bên ngoài, nếu gọi trực tiếp `tk.__so_du`, Python sẽ ném lỗi `AttributeError: 'TaiKhoan' object has no attribute '__so_du'`.
- Lưu ý: Dù Python đã đổi tên, nếu cố tình lách luật bằng `tk._TaiKhoan__so_du` thì vẫn xem được. Triết lý của Python là *"We are all consenting adults here"* (Chúng ta đều là người trưởng thành có ý thức), không có sự bảo mật tuyệt đối kiểu đóng băng phần cứng, mà là tạo rào chắn giúp tránh sai sót vô ý.

### 5.4. Dùng `@property` và Setter làm cổng kiểm soát an ninh:
Thay vì phải viết các hàm rườm rà như `get_so_du()` và `set_so_du()` kiểu Java, Python cung cấp `@property` để bạn vừa kiểm soát tính hợp lệ, vừa giữ cú pháp đọc/ghi tự nhiên như biến thường:

```python
class TaiKhoanAnToan:
    def __init__(self, tien: float):
        # Gán qua biến private
        self.__so_du = max(0.0, tien)

    # 1. CỔNG ĐỌC (Getter): Cho phép xem số dư như một biến thông thường: tk.so_du
    @property
    def so_du(self) -> float:
        return self.__so_du

    # 2. CỔNG GHI (Setter): Người gác cổng kiểm tra tính hợp lệ khi gán: tk.so_du = 500_000
    @so_du.setter
    def so_du(self, gia_tri_moi: float):
        if gia_tri_moi < 0:
            raise ValueError("CẢNH BÁO: Số dư tài khoản không thể mang giá trị âm!")
        self.__so_du = gia_tri_moi
```

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh (Có Sẵn Trong File .py)

Toàn bộ mã nguồn đầy đủ nằm trong tệp [01_lop_doi_tuong_va_phuong_thuc.py](01_lop_doi_tuong_va_phuong_thuc.py), minh họa đủ `__init__`, Instance/Class/Static Method, `@property` và Name Mangling:

```python
class TaiKhoanNganHang:
    lai_suat_nam: float = 0.05
    tong_so_tai_khoan: int = 0

    def __init__(self, chu_tai_khoan: str, so_du_ban_dau: float = 0.0) -> None:
        print(f"  ⚡ [__init__ đang chạy]: Đang làm thủ tục cấp tài khoản cho '{chu_tai_khoan}'...")
        self.chu_tai_khoan: str = chu_tai_khoan
        self.__so_du: float = max(0.0, so_du_ban_dau)
        TaiKhoanNganHang.tong_so_tai_khoan += 1

    @property
    def so_du(self) -> float:
        return self.__so_du

    @so_du.setter
    def so_du(self, gia_tri_moi: float) -> None:
        if gia_tri_moi < 0:
            raise ValueError("Cảnh báo: Số dư tài khoản không thể mang giá trị âm!")
        self.__so_du = gia_tri_moi

    def gui_tien(self, so_tien: float) -> str:
        if so_tien <= 0:
            raise ValueError("Số tiền gửi phải lớn hơn 0!")
        self.__so_du += so_tien
        return f"Nạp thành công {so_tien:,.0f} VND. Số dư mới: {self.__so_du:,.0f} VND"

    @classmethod
    def cap_nhat_lai_suat(cls, lai_suat_moi: float) -> str:
        cls.lai_suat_nam = lai_suat_moi
        return f"Cập nhật lãi suất toàn ngân hàng thành: {cls.lai_suat_nam * 100:.1f}%/năm"

    @staticmethod
    def la_so_tai_khoan_hop_le(stk: str) -> bool:
        return stk.isdigit() and len(stk) >= 8
```

### Kết quả hiển thị khi chạy `python 01_lop_doi_tuong_va_phuong_thuc.py`:
```text
--- 1. CƠ CHẾ HOẠT ĐỘNG CỦA HÀM KHỞI TẠO __init__ ---
--- INPUT ---: Khởi tạo 2 đối tượng mới
  Dòng 1: tk1 = TaiKhoanNganHang('Nguyễn Văn An', 2_000_000)
  ⚡ [__init__ đang chạy]: Đang làm thủ tục cấp tài khoản cho 'Nguyễn Văn An'...
  Dòng 2: tk2 = TaiKhoanNganHang('Trần Thị Bình') [Không truyền số dư ban đầu]
  ⚡ [__init__ đang chạy]: Đang làm thủ tục cấp tài khoản cho 'Trần Thị Bình'...

--- OUTPUT ---:
  * Tài khoản 1: Chủ sở hữu = Nguyễn Văn An | Số dư = 2,000,000 VND
  * Tài khoản 2: Chủ sở hữu = Trần Thị Bình | Số dư = 0 VND
  * Biến lớp đếm tổng: Đã tạo 2 tài khoản!

--- 2. THAO TÁC INSTANCE METHOD (PHƯƠNG THỨC THỂ HIỆN) ---
--- INPUT ---: tk1.gui_tien(500_000)
--- OUTPUT ---: Nạp thành công 500,000 VND. Số dư mới: 2,500,000 VND

--- 3. THAO TÁC CLASS METHOD VÀ STATIC METHOD ---
--- INPUT ---: TaiKhoanNganHang.cap_nhat_lai_suat(0.065)
--- OUTPUT ---: Cập nhật lãi suất toàn ngân hàng thành: 6.5%/năm
Kiểm tra định dạng STK '0123456789' hợp lệ: True
Kiểm tra định dạng STK 'ABC1234' hợp lệ: False

--- 4. TÍNH ĐÓNG GÓI, PROPERTY VÀ NAME MANGLING ---
--- INPUT ---: Gán số dư hợp lệ qua setter: tk1.so_du = 3_000_000
--- OUTPUT ---: Số dư mới qua property: 3,000,000 VND
--- INPUT ---: Cố tình gán số dư âm: tk1.so_du = -500_000
--- OUTPUT ---: [Chặn thành công]: Cảnh báo: Số dư tài khoản không thể mang giá trị âm!
```

---

## ⚠️ 7. Các Lỗi Người Mới Thường Gặp Với `__init__`

> [!WARNING]
> **Lỗi 1: Gõ sai chính tả tên hàm `__init__`**
> - ❌ `def _init_(self):` (Chỉ có 1 dấu gạch dưới mỗi bên) ➔ Python coi đây là một hàm bình thường, không tự động chạy khi khởi tạo đối tượng!
> - ❌ `def __int__(self):` (Gõ nhầm thành `int` - ép kiểu số nguyên) ➔ Đối tượng không được khởi tạo.
> - ✅ `def __init__(self):` (Đúng 2 dấu gạch dưới ở cả hai bên: `_` `_` `i` `n` `i` `t` `_` `_`).

> [!CAUTION]
> **Lỗi 2: Cố tình `return` giá trị trong `__init__`**
> - ❌ `return self.so_du` hoặc `return True` ➔ Báo lỗi `TypeError: __init__() should return None`.
> - ✅ Trong `__init__`, chỉ được phép gán các thuộc tính vào `self`, không được trả về dữ liệu.

> [!NOTE]
> **Lỗi 3: Quên truyền tham số `self` ở vị trí đầu tiên**
> - ❌ `def __init__(chu_tk, so_du):` ➔ Báo lỗi khi tạo đối tượng vì Python luôn tự động truyền đối tượng vào vị trí đầu tiên!
> - ✅ `def __init__(self, chu_tk, so_du):` (Luôn luôn để `self` ở đầu).

---

## 📝 8. Bài Tập Thực Hành Tự Luyện

### Bài 1: Xây dựng lớp `SinhVien` với biến lớp đếm sĩ số
Tạo lớp `SinhVien` có biến lớp `tong_sinh_vien = 0`, thuộc tính đối tượng `ten` và `diem` (mặc định `0.0`). Mỗi khi tạo sinh viên mới, tự động tăng `tong_sinh_vien`. Viết phương thức `xep_loai()` trả về `"Giỏi"` (>= 8.0), `"Khá"` (>= 6.5), còn lại `"Trung bình"`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class SinhVien:
    tong_sinh_vien: int = 0

    def __init__(self, ten: str, diem: float = 0.0) -> None:
        self.ten = ten
        self.diem = diem
        SinhVien.tong_sinh_vien += 1

    def xep_loai(self) -> str:
        if self.diem >= 8.0:
            return "Giỏi"
        if self.diem >= 6.5:
            return "Khá"
        return "Trung bình"

sv1 = SinhVien("An", 8.5)
sv2 = SinhVien("Bình", 6.8)
print(sv1.ten, "->", sv1.xep_loai())     # An -> Giỏi
print(sv2.ten, "->", sv2.xep_loai())     # Bình -> Khá
print("Tổng SV:", SinhVien.tong_sinh_vien)  # Tổng SV: 2
```
</details>

### Bài 2: Bảo vệ thuộc tính bằng `@property` và Setter
Tạo lớp `SanPham` có thuộc tính ẩn `__gia`. Viết `@property gia` để đọc giá và `@gia.setter` chặn mọi giá trị `<= 0` bằng `ValueError`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class SanPham:
    def __init__(self, ten: str, gia: float) -> None:
        self.ten = ten
        self.gia = gia  # Đi qua setter để kiểm tra ngay khi khởi tạo

    @property
    def gia(self) -> float:
        return self.__gia

    @gia.setter
    def gia(self, gia_moi: float) -> None:
        if gia_moi <= 0:
            raise ValueError("Giá sản phẩm phải lớn hơn 0!")
        self.__gia = float(gia_moi)

sp = SanPham("Chuột không dây", 350_000)
print(sp.gia)  # 350000.0
try:
    sp.gia = -50_000
except ValueError as e:
    print("Đã chặn:", e)
```
</details>

### Bài 3: Kết hợp `@classmethod` và `@staticmethod`
Bổ sung cho lớp `SinhVien` một `@classmethod tu_chuoi(cls, du_lieu: str)` nhận chuỗi `"Chi-9.0"` để tạo đối tượng `SinhVien`, và một `@staticmethod diem_hop_le(diem: float) -> bool` kiểm tra `0 <= diem <= 10`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class SinhVien:
    def __init__(self, ten: str, diem: float) -> None:
        if not self.diem_hop_le(diem):
            raise ValueError("Điểm phải nằm trong [0, 10]!")
        self.ten = ten
        self.diem = diem

    @classmethod
    def tu_chuoi(cls, du_lieu: str):
        ten, diem_str = du_lieu.split("-")
        return cls(ten.strip(), float(diem_str.strip()))

    @staticmethod
    def diem_hop_le(diem: float) -> bool:
        return 0.0 <= diem <= 10.0

sv = SinhVien.tu_chuoi("Chi-9.0")
print(sv.ten, sv.diem)                 # Chi 9.0
print(SinhVien.diem_hop_le(11.5))      # False
```
</details>

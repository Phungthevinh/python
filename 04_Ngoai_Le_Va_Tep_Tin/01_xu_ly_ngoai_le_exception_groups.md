# 📘 BÀI 01: XỬ LÝ NGOẠI LỆ (TRY-EXCEPT) VÀ CẨM NANG TOÀN TẬP VỀ LỆNH RAISE

---

## 💡 1. Bản Chất Ngoại Lệ: Bắt Lỗi (`try-except`) vs Ném Lỗi (`raise`)

Trong cuộc sống hàng ngày:
* **`try - except` (Túi khí an toàn / Đội cứu hộ)**: Khi xe gặp sự cố va chạm bất ngờ, túi khí bung ra bảo vệ người lái, xe không bị nát vụn. Trong code, khi có lỗi phát sinh ngoài dự tính, `try-except` tóm lấy lỗi, thông báo êm dịu cho người dùng thay vì làm sập ứng dụng (`Crash/Traceback`).
* **`raise` (Còi báo động khẩn cấp / Trọng tài rút thẻ phạt)**: Bạn là người phát hiện người dùng vi phạm luật (ví dụ: tuổi bị nhập số âm, rút tiền quá số dư). Bạn **chủ động thổi còi dừng trận đấu** và ném ra thông báo lỗi!

> [!IMPORTANT]
> **Tại sao phải dùng `raise` mà không để Python tự báo lỗi?**
> - Python chỉ tự động quăng lỗi khi vi phạm quy tắc hệ thống: chia cho 0 (`ZeroDivisionError`), truy cập mảng quá giới hạn (`IndexError`), cộng chuỗi với số (`TypeError`).
> - Python **KHÔNG THỂ BIẾT** quy tắc nghiệp vụ của bạn: Python không biết rằng tuổi người không thể âm, số dư ngân hàng không được dưới 0, hay mật khẩu phải dài trên 8 ký tự. Bạn bắt buộc phải dùng **`raise`** để bảo vệ tính toàn vẹn của dữ liệu!

---

## 🛡️ 2. Chu Trình 4 Bước Hoàn Hảo: `try - except - else - finally`

```text
try:
    # 1. Thử làm một việc có nguy cơ phát sinh lỗi
except TênLỗi as e:
    # 2. Nếu CÓ lỗi xảy ra -> Chạy khối này để giải cứu
else:
    # 3. Nếu KHÔNG có lỗi nào xảy ra -> Chạy khối này
finally:
    # 4. Dù thành công hay thất bại -> Khối này LUÔN LUÔN được chạy (ví dụ đóng file, ngắt kết nối mạng)
```

### Ví dụ minh họa:
```python
try:
    so = int(input("Nhập số chia: "))
    ket_qua = 100 / so
except ValueError:
    print("❌ Lỗi: Bạn phải nhập một số nguyên hợp lệ!")
except ZeroDivisionError:
    print("❌ Lỗi: Không thể chia cho số 0!")
else:
    print(f"✅ Phép tính thành công: 100 / {so} = {ket_qua}")
finally:
    print("🏁 Khối finally luôn chạy: Kết thúc phiên tính toán.")
```

---

## 🌳 2.1. Cây Phả Hệ Ngoại Lệ (Exception Hierarchy) & Thứ Tự Bắt Lỗi Đúng Chuẩn

Trong Python, mọi lỗi đều là **Lớp Đối Tượng (Class)** và được sắp xếp theo một cây gia phả kế thừa rõ ràng:

```text
BaseException (Cấp cao nhất hệ thống - KHÔNG ĐƯỢC kế thừa lớp này cho lỗi ứng dụng)
 ├── KeyboardInterrupt (Người dùng bấm Ctrl + C để dừng chương trình)
 ├── SystemExit (Khi gọi lệnh sys.exit())
 ├── GeneratorExit
 ├── BaseExceptionGroup (Chùm lỗi có thể chứa cả BaseException - PEP 654)
 │    └── ExceptionGroup (Chùm lỗi chỉ chứa Exception - đồng thời kế thừa Exception)
 └── Exception (Lớp Cha Gốc của TẤT CẢ các lỗi phần mềm thông thường)
      ├── ArithmeticError
      │    └── ZeroDivisionError (Lỗi chia cho 0)
      ├── LookupError
      │    ├── IndexError (Truy cập vị trí mảng ngoài phạm vi)
      │    └── KeyError (Truy vấn khóa không tồn tại trong Dict)
      ├── OSError
      │    ├── FileNotFoundError (Không tìm thấy tệp)
      │    └── PermissionError (Không đủ quyền đọc/ghi)
      ├── TypeError (Sai kiểu dữ liệu: ví dụ cộng chuỗi với số)
      └── ValueError (Đúng kiểu nhưng giá trị sai: ví dụ int("abc"))
```

### ⚠️ Ba Quy Tắc Vàng Về Thứ Tự Bắt Lỗi (Exception Handling Rules):

1. **Bắt lỗi cụ thể trước, lỗi chung chung sau:**
   Python kiểm tra các khối `except` từ trên xuống dưới. Nếu bạn đặt lớp cha (`Exception` hoặc `LookupError`) ở phía trên lớp con (`KeyError`), thì lớp con sẽ **không bao giờ được chạy** (Dead code)!
   ```python
   # ✅ ĐÚNG: Cụ thể trước, tổng quát sau
   try:
       du_lieu = bang_gia["ca_phe"]
   except KeyError:
       print("Chưa có giá cà phê!")  # Bắt đúng lỗi cụ thể này
   except Exception as e:
       print(f"Lỗi khác: {e}")        # Dự phòng cho các lỗi không ngờ tới
   ```

2. **Tuyệt đối KHÔNG dùng bare `except:` trơ trọi:**
   ```python
   # ❌ CỰC KỲ NGUY HIỂM:
   try:
       chay_chuong_trinh()
   except:   # Bắt luôn cả BaseException!
       pass
   ```
   *Hậu quả:* Người dùng bấm `Ctrl + C` trên bàn phím (`KeyboardInterrupt`) chương trình cũng nuốt chửng không cho dừng, khiến ứng dụng bị treo cứng vĩnh viễn! Luôn luôn viết rõ: `except Exception:`.

3. **Luôn kế thừa từ `Exception`, không bao giờ kế thừa `BaseException`:**
   Khi tạo Custom Exception cho dự án của bạn:
   - ✅ `class MyCustomError(Exception): pass` (Đúng chuẩn PEP 8).
   - ❌ `class MyCustomError(BaseException): pass` (Sai nghiêm trọng).

---

## 🚀 3. Cẩm Nang Chi Tiết Về Lệnh `raise` (Từ Cơ Bản Đến Nâng Cao)

Lệnh `raise` trong Python có 5 cấp độ sử dụng từ cơ bản đến trình độ kỹ sư chuyên nghiệp:

### Cấp Độ 1: Chủ Động Kích Hoạt Ngoại Lệ Tích Hợp (Built-in Exceptions)
Khi phát hiện dữ liệu đầu vào không hợp lý, hãy ném ngay các kiểu lỗi chuẩn của Python kèm thông điệp rõ ràng:

```python
def tinh_tien_ve(tuoi: int) -> int:
    if not isinstance(tuoi, int):
        # Ném lỗi kiểu dữ liệu nếu người dùng truyền chuỗi hoặc số thực
        raise TypeError(f"Tuổi phải là số nguyên, không được là {type(tuoi).__name__}!")
    
    if tuoi < 0 or tuoi > 150:
        # Ném lỗi giá trị nếu tuổi nằm ngoài giới hạn sinh học con người
        raise ValueError(f"Tuổi không hợp lệ: {tuoi}. Tuổi phải từ 0 đến 150!")
    
    return 0 if tuoi < 6 else 100_000
```

#### 📋 Bảng tra cứu các ngoại lệ Built-in thường dùng nhất với `raise`:
| Tên Ngoại Lệ | Ý Nghĩa Nghiệp Vụ Thường Gặp |
| :--- | :--- |
| **`ValueError`** | Kiểu dữ liệu đúng (ví dụ là số) nhưng giá trị không hợp lệ (số âm, chuỗi rỗng). |
| **`TypeError`** | Kiểu dữ liệu truyền vào sai hoàn toàn (truyền chuỗi `"abc"` vào hàm tính toán). |
| **`KeyError`** | Cố tình truy vấn một khóa quan trọng không tồn tại trong từ điển cấu hình. |
| **`IndexError`** | Vị trí chỉ mục yêu cầu nằm ngoài phạm vi danh sách. |
| **`FileNotFoundError`**| Tệp tin bắt buộc phục vụ chương trình không tồn tại trên ổ cứng. |
| **`PermissionError`** | Người dùng không đủ quyền hạn (quyền Admin, quyền đọc ghi file). |

---

### Cấp Độ 2: Tự Tạo Ngoại Lệ Nghiệp Vụ Riêng (Custom Exception)
Trong các dự án thực tế lớn hoặc khi viết thư viện, việc dùng chung `ValueError` sẽ khiến các lập trình viên khác rất khó phân biệt đâu là lỗi do nhập liệu sai, đâu là lỗi nghiệp vụ chuyên biệt. Ta tự tạo Exception bằng cách **kế thừa lớp `Exception`**:

```python
class SoDuKhongDuError(Exception):
    """Ném ra khi tài khoản không đủ tiền để thực hiện giao dịch."""
    def __init__(self, so_du: float, so_rut: float):
        self.so_du = so_du
        self.so_rut = so_rut
        super().__init__(f"Không thể rút {so_rut:,.0f}đ vì số dư tài khoản chỉ còn {so_du:,.0f}đ!")

# Sử dụng trong nghiệp vụ:
def rut_tien(so_du: float, so_rut: float) -> float:
    if so_rut > so_du:
        raise SoDuKhongDuError(so_du, so_rut)
    return so_du - so_rut
```

---

### Cấp Độ 3: Re-raising - Bắt Lỗi, Ghi Log Rồi Ném Tiếp Bằng `raise` Đơn Độc
Trong kiến trúc phần mềm nhiều lớp (Service Layer ➔ Controller Layer ➔ UI Layer):
- Tầng trung gian muốn **bắt lỗi để ghi log điều tra** (logging).
- Nhưng tầng trung gian **không được dập tắt lỗi**, mà phải để lỗi tiếp tục bay lên tầng UI cho người dùng biết.
- Sử dụng cú pháp: **`raise` đứng một mình không kèm đối số** bên trong khối `except`:

```python
def xu_ly_giao_dich(so_du: float, so_rut: float):
    try:
        rut_tien(so_du, so_rut)
    except SoDuKhongDuError as e:
        # 1. Ghi log cảnh báo vào hệ thống giám sát
        print(f"[LOG SERVER]: Cảnh báo gian lận hoặc thiếu số dư: {e}")
        # 2. Ném tiếp chính xác ngoại lệ đó lên tầng giao diện người dùng
        raise
```

---

### Cấp Độ 4: Nối Chuỗi Lỗi (Exception Chaining) Với `raise ... from ...` (PEP 3134)
Kỹ thuật đóng gói ngoại lệ giúp biến một lỗi cấp thấp (lỗi driver mạng, lỗi socket, lỗi cú pháp SQL) thành một lỗi cấp cao có ý nghĩa nghiệp vụ, nhưng **vẫn giữ lại dấu vết nguyên nhân gốc rễ** (`Root Cause`).

```python
class ThanhToanError(Exception):
    pass

def goi_cong_thanh_toan_momo(so_tien: float):
    try:
        # Giả sử hàm socket mạng gặp sự cố rớt mạng
        raise ConnectionResetError("Mất kết nối với máy chủ thanh toán")
    except ConnectionResetError as net_err:
        # Cú pháp `from net_err` sẽ gắn nguyên nhân gốc vào thuộc tính `__cause__`
        raise ThanhToanError("Hệ thống thanh toán tạm thời bảo trì, xin thử lại sau!") from net_err
```

> [!TIP]
> **Che giấu lỗi hệ thống để bảo mật (`raise ... from None`)**:
> Nếu bạn viết API công khai và không muốn để lộ chi tiết cấu trúc thư mục máy chủ hoặc mật khẩu CSDL cho hacker xem trong Traceback, hãy dùng cú pháp `raise ... from None`:
> ```python
> try:
>     ket_noi_database(mat_khau_bi_mat)
> except InternalDatabaseDriverError:
>     raise AccessDeniedError("Truy cập bị từ chối") from None  # Xóa sạch vết lỗi nội bộ!
> ```

---

### Cấp Độ 5: Gắn Thêm Ghi Chú Chẩn Đoán Bằng `add_note()` (PEP 678)
Từ Python 3.11 và Python 3.15, mọi Exception đều có phương thức `e.add_note("...")`. Bạn có thể gắn thêm các hướng dẫn khắc phục sự cố mà không làm thay đổi thông điệp gốc của lỗi:

```python
try:
    ket_qua = 10 / 0
except ZeroDivisionError as e:
    e.add_note("💡 Gợi ý xử lý: Hãy kiểm tra giá trị của biến mẫu số trước khi gọi phép chia.")
    raise
```

---

## ⚖️ 4. Bảng So Sánh: Khi Nào Dùng `raise` vs `assert` vs `return None`

| Tiêu chí | Dùng `raise` | Dùng `assert` | Dùng `return None / False` |
| :--- | :--- | :--- | :--- |
| **Mục đích** | Bắt buộc dừng chương trình khi dữ liệu vi phạm nghiệp vụ. | Kiểm tra nhanh nội bộ trong lúc lập trình viên viết code (Debug). | Khi việc không tìm thấy kết quả là một tình huống bình thường. |
| **Môi trường chạy** | Hoạt động an toàn 100% trong mọi môi trường (Production). | **Bị vô hiệu hóa** hoàn toàn khi chạy cờ tối ưu `python -O`. | Hoạt động mọi lúc. |
| **Khuyên dùng** | ✅ **Chuẩn mực cao nhất** cho xác thực dữ liệu đầu vào. | ⚠️ Chỉ dùng trong Unit Test hoặc kiểm tra giả định nội bộ hàm. | Phù hợp khi tìm kiếm phần tử: `dict.get()`. |

> [!CAUTION]
> **Tuyệt đối KHÔNG dùng `assert` để kiểm tra dữ liệu người dùng hay bảo mật!**
> Khi triển khai dự án lên máy chủ với lệnh `python -O app.py`, toàn bộ các câu lệnh `assert` sẽ bị trình thông dịch bỏ qua, khiến hệ thống mất hoàn toàn lớp phòng thủ! Luôn luôn dùng **`if ...: raise ...`**.

---

## 🌟 5. Xử Lý Đa Ngoại Lệ: `ExceptionGroup` và `except*` (PEP 654)

Khi chạy các chương trình bất đồng bộ (`asyncio`) hoặc đa luồng (`concurrent.futures`), nhiều lỗi có thể đồng thời phát sinh. Python cung cấp `ExceptionGroup` để gom tất cả các lỗi lại và dùng `except*` (có dấu sao) để bóc tách:

```python
nhom_loi = ExceptionGroup(
    "Lỗi đồng bộ dữ liệu",
    [
        ValueError("ID khách hàng không tồn tại"),
        TypeError("Số dư phải là số"),
        ValueError("Email thiếu ký tự @")
    ]
)

try:
    raise nhom_loi
except* ValueError as eg:
    print(f"Bắt được {len(eg.exceptions)} lỗi kiểu ValueError")
except* TypeError as eg:
    print(f"Bắt được {len(eg.exceptions)} lỗi kiểu TypeError")
```

### ✨ Cú pháp mới Python 3.14+ / 3.15: `except` và `except*` không cần ngoặc đơn (PEP 758)
Từ Python 3.14 trở đi, khi bắt nhiều loại ngoại lệ mà **không dùng `as e`**, bạn có thể bỏ cặp dấu ngoặc đơn bao quanh:
```python
# Trước Python 3.14:
try:
    int("abc")
except (ValueError, TypeError):
    print("Dữ liệu không hợp lệ!")

# Python 3.14 / 3.15+ (PEP 758 - gọn gàng hơn):
try:
    int("abc")
except ValueError, TypeError:
    print("Dữ liệu không hợp lệ!")

# Tương tự cho except* (khi không dùng as):
try:
    raise ExceptionGroup("Lỗi", [ValueError("x"), KeyError("y")])
except* ValueError, KeyError:
    print("Đã xử lý nhóm lỗi ValueError / KeyError!")
```
> [!NOTE]
> Nếu bạn cần đặt tên biến bằng `as e`, vẫn **bắt buộc** giữ dấu ngoặc đơn: `except (ValueError, TypeError) as e:`.

---

## 📥📤 6. Ví Dụ Chạy Thử Hoàn Chỉnh (Input / Output)

Dưới đây là mã nguồn chạy thực tế nằm trong tệp [01_xu_ly_ngoai_le_exception_groups.py](01_xu_ly_ngoai_le_exception_groups.py):

```python
class SoDuKhongDuError(Exception):
    def __init__(self, so_du: float, so_rut: float):
        self.so_du = so_du
        self.so_rut = so_rut
        super().__init__(f"Cần rút {so_rut:,.0f}đ nhưng số dư chỉ còn {so_du:,.0f}đ!")

def rut_tien(so_du: float, so_rut: float) -> float:
    if so_rut <= 0:
        raise ValueError("Số tiền rút phải lớn hơn 0!")
    if so_rut > so_du:
        raise SoDuKhongDuError(so_du, so_rut)
    return so_du - so_rut

# --- INPUT ---
# Trường hợp 1: Rút số tiền âm (-100,000đ)
# Trường hợp 2: Rút vượt quá số dư (Rút 5,000,000đ trong khi số dư chỉ có 2,000,000đ)
# Trường hợp 3: Rút tiền hợp lệ (Rút 500,000đ từ 2,000,000đ)

print("--- INPUT ---: Thực hiện 3 giao dịch kiểm thử")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
so_du_hien_tai = 2_000_000

for tien_rut in [-100_000, 5_000_000, 500_000]:
    try:
        so_du_hien_tai = rut_tien(so_du_hien_tai, tien_rut)
        print(f"  ✅ Rút thành công {tien_rut:,.0f}đ -> Số dư còn lại: {so_du_hien_tai:,.0f}đ")
    except ValueError as e:
        print(f"  ❌ Lỗi nhập liệu (ValueError): {e}")
    except SoDuKhongDuError as e:
        print(f"  ❌ Lỗi nghiệp vụ (SoDuKhongDuError): {e}")
```

### Kết quả hiển thị:
```text
--- INPUT ---: Thực hiện 3 giao dịch kiểm thử

--- OUTPUT ---:
  ❌ Lỗi nhập liệu (ValueError): Số tiền rút phải lớn hơn 0!
  ❌ Lỗi nghiệp vụ (SoDuKhongDuError): Cần rút 5,000,000đ nhưng số dư chỉ còn 2,000,000đ!
  ✅ Rút thành công 500,000đ -> Số dư còn lại: 1,500,000đ
```

---

## ⚠️ 7. Các Sai Lầm Kinh Điển Người Mới Hay Mắc Phải Với `raise`

> [!WARNING]
> **Lỗi 1: Dùng lệnh `raise` với chuỗi ký tự thay vì lớp Exception**
> - ❌ `raise "Có lỗi xảy ra!"` ➔ Gây ra lỗi `TypeError: exceptions must derive from BaseException`.
> - ✅ `raise ValueError("Có lỗi xảy ra!")` (Luôn luôn truyền thông điệp vào bên trong một Exception class).

> [!WARNING]
> **Lỗi 2: Quên kế thừa lớp `Exception` khi tạo ngoại lệ riêng**
> - ❌ `class MyError: pass` ➔ Không thể dùng với lệnh `raise MyError()`.
> - ✅ `class MyError(Exception): pass` (Bắt buộc phải kế thừa `Exception`).

> [!CAUTION]
> **Lỗi 3: Bắt lỗi quá rộng rồi nuốt chửng lỗi (Silent Failure)**
> ```python
> # ❌ RẤT NGUY HIỂM: Làm bạn không bao giờ biết ứng dụng bị hỏng ở đâu
> try:
>     do_something()
> except Exception:
>     pass  # Nuốt chửng lỗi, coi như không có chuyện gì xảy ra!
> 
> # ✅ CÁCH LÀM CHUẨN: Bắt đúng loại lỗi hoặc ít nhất phải ghi log / ném tiếp
> try:
>     do_something()
> except SpecificError as e:
>     logger.error(f"Lỗi: {e}")
>     raise  # Hoặc xử lý phương án dự phòng
> ```

---

## 📝 8. Bài Tập Thực Hành Tự Luyện

### Bài 1: Tạo Custom Exception cho hệ thống đặt hàng
Tạo ngoại lệ `HetHangError(Exception)` lưu thuộc tính `ten_sp` và `so_luong_con`. Viết hàm `dat_hang(ten_sp, ton_kho, so_mua)` ném `HetHangError` nếu `so_mua > ton_kho`, rồi bắt lỗi và in thông báo thân thiện.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
class HetHangError(Exception):
    def __init__(self, ten_sp: str, so_luong_con: int) -> None:
        self.ten_sp = ten_sp
        self.so_luong_con = so_luong_con
        super().__init__(f"Sản phẩm '{ten_sp}' chỉ còn {so_luong_con} chiếc!")

def dat_hang(ten_sp: str, ton_kho: int, so_mua: int) -> str:
    if so_mua <= 0:
        raise ValueError("Số lượng mua phải > 0")
    if so_mua > ton_kho:
        raise HetHangError(ten_sp, ton_kho)
    return f"Đặt thành công {so_mua} x {ten_sp}"

try:
    dat_hang("Bàn phím cơ", ton_kho=2, so_mua=5)
except HetHangError as e:
    print("Thông báo:", e)
```
</details>

### Bài 2: Exception Chaining (`raise ... from ...`) & `add_note()`
Viết hàm `doc_cau_hinh_so(raw: str) -> int` chuyển `raw` sang `int`. Nếu gặp `ValueError`, bọc lại thành `RuntimeError("Cấu hình không hợp lệ") from err` và gắn thêm ghi chú bằng `.add_note("Kiểm tra lại file config.json")`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
def doc_cau_hinh_so(raw: str) -> int:
    try:
        return int(raw)
    except ValueError as err:
        loi = RuntimeError("Cấu hình không hợp lệ")
        loi.add_note("Kiểm tra lại file config.json")
        raise loi from err

try:
    doc_cau_hinh_so("abc")
except RuntimeError as e:
    print("Lỗi:", e)
    print("Nguyên nhân gốc:", repr(e.__cause__))
    print("Ghi chú:", e.__notes__)
```
</details>

### Bài 3: Bóc tách `ExceptionGroup` bằng `except*` và cú pháp PEP 758
Tạo một `ExceptionGroup` chứa `ValueError("Tuổi âm")`, `KeyError("email")`, `TypeError("Sai kiểu")`. Dùng `except* ValueError, TypeError:` (PEP 758) và `except* KeyError as eg:` để xử lý.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
try:
    raise ExceptionGroup(
        "Lỗi form đăng ký",
        [ValueError("Tuổi âm"), KeyError("email"), TypeError("Sai kiểu")],
    )
except* ValueError, TypeError:
    print("Đã xử lý lỗi giá trị/kiểu dữ liệu (PEP 758)")
except* KeyError as eg:
    print("Thiếu trường:", [str(e) for e in eg.exceptions])
```
</details>

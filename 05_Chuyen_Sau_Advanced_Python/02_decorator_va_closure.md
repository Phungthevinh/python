# 📘 BÀI 02: TOÀN TẬP VÙNG BAO ĐÓNG (CLOSURE) VÀ DECORATOR NÂNG CAO

---

## 🎯 Góc Nhìn Người Học: Chiếc Hộp Quà Bọc Thêm Nơ

Khi mới bắt đầu học lập trình, bạn thường nghĩ một hàm chỉ đơn giản là nhận đầu vào và nhả ra đầu ra. Nhưng trong Python:
- **Hàm thực chất là một đối tượng (Object)** có thể truyền đi khắp nơi như một món quà.
- **Closure (Vùng bao đóng)**: Giống như việc bạn cho một món quà vào chiếc hộp, rồi bỏ thêm vào đó một mảnh giấy ghi chú riêng (`biến cục bộ của hàm cha`). Dù người nhận đem chiếc hộp đi xa đến đâu, mảnh giấy đó vẫn luôn ở bên trong hộp!
- **Decorator**: Giống như bạn bọc thêm một lớp giấy gói hoa văn và gắn chiếc nơ xinh xắn (`wrapper`) quanh món quà ban đầu. Món quà bên trong không hề thay đổi, nhưng nó được gia tăng thêm giá trị (đo thời gian, ghi log, kiểm tra quyền đăng nhập, tự động thử lại khi lỗi)!

---

## 1. Nền Tảng: Hàm Là "Công Dân Hạng Nhất" (First-Class Functions)

Trong Python, bạn có thể đối xử với một hàm giống hệt như một số nguyên hay chuỗi:
1. Gán hàm cho biến: `tinh_tong = sum`.
2. Truyền hàm làm tham số cho hàm khác: `map(str, [1, 2, 3])`.
3. Viết một hàm trả về một hàm con khác!

---

## 2. Vùng Bao Đóng (Closure) & Từ Khóa `nonlocal`

Hãy xem xét cấu trúc của một Closure:
```python
def tao_ham_luy_thua(so_mu: int):
    # Hàm cha kết thúc sau khi return tinh,
    # nhưng biến `so_mu` vẫn được hàm con giữ lại trong `__closure__`!
    def tinh(co_so: int) -> int:
        return co_so ** so_mu
    return tinh

binh_phuong = tao_ham_luy_thua(2)
print(binh_phuong(5))  # 25
```

### ⚠️ Cạm bẫy với từ khóa `nonlocal`:
Nếu hàm con muốn **thay đổi giá trị** của biến thuộc hàm cha (thay vì chỉ đọc), Python sẽ tưởng bạn đang gán cho một biến cục bộ mới và quăng lỗi `UnboundLocalError`:

```python
def tao_bo_dem():
    dem = 0
    def tang():
        nonlocal dem  # BẮT BUỘC có nonlocal để báo hiệu: biến 'dem' thuộc hàm cha!
        dem += 1
        return dem
    return tang

bo_dem = tao_bo_dem()
print(bo_dem())  # 1
print(bo_dem())  # 2
```

---

## 3. Bản Chất Của Cú Pháp `@decorator`

Cú pháp dấu `@` chỉ là **"cú pháp đường mật" (Syntactic Sugar)**:

```python
@do_thoi_gian
def tinh_toan():
    pass

# Dòng code trên thực chất tương đương 100% với:
tinh_toan = do_thoi_gian(tinh_toan)
```

Decorator là một hàm nhận vào hàm gốc `func`, trả về một hàm mới `wrapper` bọc ngoài `func`.

---

## 4. Phân Biệt Decorator 2 Lớp vs Decorator 3 Lớp

### 4.1. Decorator 2 Lớp (Không nhận tham số cấu hình)
Dùng cho các logic đơn giản như đo thời gian, ghi log:
```python
import functools
import time

def do_thoi_gian(func):
    @functools.wraps(func)  # Bảo toàn tên hàm và docstring
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        ket_qua = func(*args, **kwargs)
        t1 = time.perf_counter()
        print(f"⏱️ Thời gian chạy: {(t1 - t0)*1000:.3f} ms")
        return ket_qua
    return wrapper
```

### 4.2. Decorator 3 Lớp (Có tham số cấu hình)
Dùng khi bạn muốn truyền cấu hình (ví dụ số lần thử lại `@thu_lai_khi_loi(so_lan=3)`):
- **Lớp 1 (Ngoài cùng)**: Nhận tham số cấu hình (`so_lan=3`).
- **Lớp 2 (Ở giữa)**: Nhận hàm mục tiêu (`func`).
- **Lớp 3 (Bên trong cùng)**: Nhận tham số gọi hàm (`*args, **kwargs`).

```python
def thu_lai_khi_loi(so_lan=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(1, so_lan + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Lần {i} lỗi: {e}")
                    if i == so_lan:
                        raise  # Dùng bare `raise` để giữ nguyên traceback gốc!
        return wrapper
    return decorator
```

---

## 5. Xếp Chồng Nhiều Decorator (Stacking Decorators)

Khi một hàm có nhiều decorator xếp chồng lên nhau, thứ tự áp dụng là **từ dưới lên trên** (hoặc từ trong ra ngoài):

```python
@in_hoa
@boc_the_html("strong")
def xin_chao(ten):
    return f"chào {ten}"

# Tương đương với:
# xin_chao = in_hoa(boc_the_html("strong")(xin_chao))
# Kết quả với 'nam': "<STRONG>CHÀO NAM</STRONG>"
```

### Kết quả hiển thị khi chạy `python 02_decorator_va_closure.py`:
```text
--- 1. CLOSURE (BAO ĐÓNG HÀM) VÀ TỪ KHÓA NONLOCAL ---
  * 5^2 (Bình phương): 25
  * 5^3 (Lập phương) : 125
  * Vé phát số: #101 -> #102 -> #103

--- 2. DECORATOR ĐO THỜI GIAN CHẠY CODE ---
  ⏱️ Hàm [tinh_giai_thua] chạy trong: ~0.05 ms
  * Số chữ số của 500! là: 1135 chữ số.
  * Tên hàm được bảo toàn nhờ wraps: tinh_giai_thua

--- 3. DECORATOR NHẬN THAM SỐ (@THU_LAI_KHI_LOI) ---
  ⚠️ Lần thử 1/3 thất bại (Kết nối timeout!). Thử lại...
  ⚠️ Lần thử 2/3 thất bại (Kết nối timeout!). Thử lại...
  * Kết quả cuối: Đã kết nối máy chủ thành công!

--- 4. XẾP CHỒNG NHIỀU DECORATOR (STACKING) ---
--- OUTPUT ---: <STRONG>CHÀO MỪNG PYTHON</STRONG>
```

---

## ⚠️ 6. Cạm Bẫy & Lỗi Sai Hay Gặp Với Closure & Decorator

1. **Quên `@functools.wraps(func)`**:
   - `func.__name__` bị đổi thành `"wrapper"`, `func.__doc__` bị mất sạch.
   - Các framework như FastAPI, Flask hay Sphinx không nhận diện đúng hàm và route API!
2. **Quên `nonlocal` khi cập nhật biến của hàm cha**: Gây ra `UnboundLocalError`.
3. **Dùng `raise e` thay vì bare `raise` khi ném lại lỗi trong `wrapper`**: `raise e` tạo thêm một tầng traceback không cần thiết; luôn dùng `raise` đứng một mình.
4. **Nhầm thời điểm chạy của Decorator**: Code nằm trong thân hàm `decorator(func)` (bên ngoài `wrapper`) chạy **ngay lúc định nghĩa/import hàm**, không phải lúc gọi hàm!

---

## 7. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Decorator kiểm tra quyền truy cập (Role-based access)
Viết một decorator `@yeu_cau_quyen("admin")` kiểm tra tham số `vai_tro` truyền vào hàm. Nếu `vai_tro != "admin"`, ném lỗi `PermissionError("Không có quyền truy cập!")`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import functools

def yeu_cau_quyen(quyen_can_co: str):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Giả định tham số 'vai_tro' được truyền dưới dạng keyword argument
            vai_tro_hien_tai = kwargs.get("vai_tro", "guest")
            if vai_tro_hien_tai != quyen_can_co:
                raise PermissionError(f"Cần quyền '{quyen_can_co}', quyền của bạn là '{vai_tro_hien_tai}'")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@yeu_cau_quyen("admin")
def xoa_nguoi_dung(user_id: int, vai_tro: str = "guest"):
    return f"Đã xóa người dùng {user_id}"

# Thử nghiệm:
# xoa_nguoi_dung(10, vai_tro="admin") -> Thành công
# xoa_nguoi_dung(10, vai_tro="user")  -> PermissionError
```
</details>

---

### 📝 Bài tập 2: Decorator dạng Lớp (Class Decorator với `__call__`)
Viết một class `DemSoLanGoi` đóng vai trò là một Decorator đếm số lần một hàm đã được gọi trong suốt chương trình.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import functools

class DemSoLanGoi:
    def __init__(self, func):
        self.func = func
        self.so_lan = 0
        functools.update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        self.so_lan += 1
        print(f"Hàm [{self.func.__name__}] được gọi lần thứ: {self.so_lan}")
        return self.func(*args, **kwargs)

@DemSoLanGoi
def gui_thong_bao(tin: str):
    return f"Tin nhắn: {tin}"

gui_thong_bao("Chào bạn") # Lần 1
gui_thong_bao("Tạm biệt") # Lần 2
```
</details>

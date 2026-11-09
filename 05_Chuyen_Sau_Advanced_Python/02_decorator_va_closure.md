# 📘 BÀI 02: TOÀN TẬP VÙNG BAO ĐÓNG (CLOSURE) VÀ DECORATOR NÂNG CAO

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ làm sáng tỏ 2 khái niệm thuộc hàng "nghệ thuật" trong Python:
1. **Hàm là công dân hạng nhất (First-Class Citizen) trong Python**.
2. **Vùng bao đóng (Closure) là gì và tại sao hàm con lại nhớ được biến của hàm cha ngay cả khi hàm cha đã kết thúc?**
3. **Giải mã Decorator 2 lớp (Decorator thông thường) và Decorator 3 lớp (Decorator có tham số cấu hình)**.
4. **Tại sao bắt buộc phải dùng `@functools.wraps`?**

---

## 💡 1. Nền Tảng: Hàm Là "Công Dân Hạng Nhất" (First-Class Functions)

Trong Python, Hàm không phải là một cấu trúc cú pháp cứng nhắc, mà **Hàm thực chất là một Đối Tượng (Object)** giống hệt như một con số hay một chuỗi chữ:
- Bạn có thể gán hàm vào một biến: `phep_tinh = sum`.
- Bạn có thể truyền hàm làm tham số vào một hàm khác.
- Bạn có thể viết một hàm trả về một hàm khác!

---

## 🔒 2. Vùng Bao Đóng (Closure) Là Gì?

Hãy xem đoạn code sau:

```python
def tao_ham_luy_thua(so_mu: int):
    # Biến 'so_mu' thuộc phạm vi của hàm cha
    def tinh(co_so: int) -> int:
        # Hàm con 'tinh' sử dụng biến 'so_mu' của hàm cha
        return co_so ** so_mu

    return tinh  # Trả về CHÍNH HÀM CON (không có dấu ngoặc tròn ())
```

Bây giờ ta sử dụng nó:
```python
binh_phuong = tao_ham_luy_thua(2)
lap_phuong = tao_ham_luy_thua(3)

print(binh_phuong(5))  # 5^2 = 25
print(lap_phuong(5))   # 5^3 = 125
```

> [!NOTE]
> **Hiện tượng kỳ diệu ở đây là gì?**  
> Khi hàm `tao_ham_luy_thua(2)` chạy xong, theo lý thuyết thông thường, biến `so_mu = 2` sẽ bị xóa khỏi bộ nhớ.  
> Nhưng hàm con `binh_phuong` **vẫn nhớ như in số 2**!  
> **Đó chính là Closure (Vùng bao đóng)**: Hàm con "đóng gói" và mang theo toàn bộ các biến môi trường của hàm cha trong một thuộc tính bí mật gọi là `__closure__`!

---

## 🎁 3. Bản Chất Của Decorator

Cú pháp `@` thực chất chỉ là **"cú pháp đường mật" (Syntactic Sugar)**:

```python
@do_thoi_gian
def tinh_toan():
    pass

# Dòng code trên thực chất tương đương 100% với:
tinh_toan = do_thoi_gian(tinh_toan)
```

Decorator là một hàm nhận vào một hàm gốc, bọc nó lại bên trong một hàm vỏ bọc (`wrapper`), rồi trả về hàm vỏ bọc đó!

---

## 🪆 4. Phân Biệt Decorator 2 Lớp vs Decorator 3 Lớp (Có Tham Số)

Đây là nơi 90% lập trình viên bị rối não. Hãy cùng nhìn vào sơ đồ cấu trúc:

### 4.1. Decorator 2 lớp (Không có tham số):
Dùng khi bạn chỉ cần bọc hàm mà không cần cấu hình gì thêm (ví dụ: `@do_thoi_gian`):
- **Lớp 1 (Ngoài cùng)**: Nhận vào hàm mục tiêu `func`.
- **Lớp 2 (Bên trong)**: Hàm `wrapper(*args, **kwargs)` thực thi logic trước và sau khi gọi `func`.

### 4.2. Decorator 3 lớp (Có tham số cấu hình):
Dùng khi bạn muốn truyền tham số cấu hình cho Decorator (ví dụ: `@thu_lai_khi_loi(so_lan=3)`):
- **Lớp 1 (Ngoài cùng nhất)**: Nhận tham số cấu hình (ở đây là `so_lan = 3`).
- **Lớp 2 (Ở giữa)**: Nhận vào hàm mục tiêu `func`.
- **Lớp 3 (Bên trong cùng)**: Hàm `wrapper(*args, **kwargs)` chứa vòng lặp `while lan_thu < so_lan`.

```text
def thu_lai_khi_loi(so_lan=3):              # <--- LỚP 1: Nhận tham số cấu hình
    def decorator(func):                   # <--- LỚP 2: Nhận hàm gốc
        def wrapper(*args, **kwargs):      # <--- LỚP 3: Thực thi logic lặp lại
            ...
        return wrapper
    return decorator
```

---

## 🛡️ 5. Tại Sao Bắt Buộc Phải Dùng `@functools.wraps`?

Nếu bạn viết Decorator mà quên dòng `@functools.wraps(func)`:
- Tên của hàm gốc `func.__name__` sẽ bị biến thành `"wrapper"`!
- Ghi chú tài liệu của hàm `func.__doc__` sẽ bị xóa sạch!
- Các thư viện tạo tài liệu tự động (như Swagger / OpenAPI trong FastAPI) sẽ bị hỏng hoàn toàn.  
➔ **Luôn luôn đặt `@functools.wraps(func)` ngay trên đầu hàm `wrapper`!**

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 02_decorator_va_closure.py
import time
import functools
from typing import Callable, Any


# --- 1. CLOSURE (VÙNG BAO ĐÓNG) ---
def tao_ham_tinh_luy_thua(so_mu: int) -> Callable[[int], int]:
    def tinh(co_so: int) -> int:
        return co_so ** so_mu
    return tinh


# --- 2. DECORATOR 2 LỚP: ĐO THỜI GIAN CHẠY ---
def do_thoi_gian(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        bat_dau = time.perf_counter()
        ket_qua = func(*args, **kwargs)
        ket_thuc = time.perf_counter()
        print(f"  ⏱️ Hàm [{func.__name__}] chạy xong trong: {(ket_thuc - bat_dau)*1000:.4f} ms")
        return ket_qua
    return wrapper


# --- 3. DECORATOR 3 LỚP: TỰ ĐỘNG THỬ LẠI KHI MẠNG LỖI ---
def thu_lai_khi_loi(so_lan: int = 3) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            lan_thu = 0
            while lan_thu < so_lan:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    lan_thu += 1
                    print(f"  ⚠️ Lần thử {lan_thu}/{so_lan} thất bại ({e}). Đang thử lại...")
                    if lan_thu >= so_lan:
                        raise e
        return wrapper
    return decorator


# --- ÁP DỤNG CÁC DECORATOR ---
@do_thoi_gian
def tinh_giai_thua(n: int) -> int:
    kq = 1
    for i in range(1, n + 1):
        kq *= i
    return kq


so_lan_goi_demo = 0

@thu_lai_khi_loi(so_lan=3)
def ket_noi_server() -> str:
    global so_lan_goi_demo
    so_lan_goi_demo += 1
    # Giả lập 2 lần đầu bị lỗi mạng, lần thứ 3 mới thành công
    if so_lan_goi_demo < 3:
        raise ConnectionError("Timeout kết nối máy chủ!")
    return "Đã kết nối thành công tới Database Server!"


# --- THỰC THI KIỂM THỬ ĐẦU VÀO VÀ ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO CLOSURES VÀ DECORATORS NÂNG CAO")
    print("=" * 70)

    # 1. Test Closure
    print("\n--- 1. CLOSURE (BAO ĐÓNG HÀM) ---")
    binh_phuong = tao_ham_tinh_luy_thua(2)
    lap_phuong = tao_ham_luy_thua(3)
    print("--- INPUT ---: Cơ số = 5")
    print("--- OUTPUT ---:")
    print(f"  * 5^2 (Bình phương): {binh_phuong(5)}")
    print(f"  * 5^3 (Lập phương) : {lap_phuong(5)}")

    # 2. Test Decorator 2 lớp
    print("\n--- 2. DECORATOR 2 LỚP ĐO THỜI GIAN (@DO_THOI_GIAN) ---")
    print("--- INPUT ---: Tính 500! với hàm tinh_giai_thua(500)")
    print("--- OUTPUT ---:")
    res = tinh_giai_thua(500)
    print(f"  * Số chữ số của 500! : {len(str(res))} chữ số")
    print(f"  * Tên hàm bảo toàn   : {tinh_giai_thua.__name__}")

    # 3. Test Decorator 3 lớp
    print("\n--- 3. DECORATOR 3 LỚP NHẬN THAM SỐ (@THU_LAI_KHI_LOI(SO_LAN=3)) ---")
    print("--- INPUT ---: Gọi hàm mạng chập chờn (mất 3 lần thử)")
    print("--- OUTPUT ---:")
    thong_bao = ket_noi_server()
    print(f"  * Kết quả cuối: {thong_bao}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

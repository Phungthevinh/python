# 📘 BÀI 01: TỐI ƯU HÓA BỘ NHỚ RAM VỚI `__slots__` VÀ `tracemalloc`

---

## 💡 1. Bí Mật Đằng Sau Các Đối Tượng Python: `__dict__`

Mặc định trong Python, mỗi khi bạn định nghĩa và khởi tạo một đối tượng từ Class:
```python
class NguoiDung:
    def __init__(self, ten: str, tuoi: int):
        self.ten = ten
        self.tuoi = tuoi
```
Python sẽ **ngầm tạo một cuốn từ điển nội bộ (`__dict__`)** bên trong từng đối tượng để lưu trữ các thuộc tính. Nhờ đó, bạn có thể tự do gán thêm bất kỳ thuộc tính mới nào vào bất cứ lúc nào (`user.dia_chi = "Hà Nội"`).

> 🧠 **Ẩn dụ đời thực:**
> - **Lớp thông thường (`__dict__`)**: Giống như bạn mua cho mỗi nhân viên một **chiếc ba lô du lịch khổng lồ có 50 ngăn kéo**. Nhân viên muốn nhét thêm bao nhiêu đồ đạc tùy ý. Nếu công ty chỉ có 5 nhân viên thì không sao, nhưng nếu công ty có **1,000,000 nhân viên**, bạn sẽ phá sản vì tiền mua 1 triệu chiếc ba lô cồng kềnh ngốn sạch diện tích văn phòng (bộ nhớ RAM)!
> - **Lớp tối ưu (`__slots__`)**: Giống như **khuôn đồ nghề đúc sẵn cố định đúng 2 vị trí**: chỉ để vừa đúng chiếc thẻ tên và chiếc đồng hồ. Không nhét thêm đồ linh tinh được, nhưng kích thước siêu nhẹ và gọn gàng, tiết kiệm ngay 60% diện tích văn phòng!

---

## 🛠️ 2. Cú Pháp & Bảng So Sánh Chi Phí Bộ Nhớ

### 2.1. Khai báo `__slots__`
Chỉ cần khai báo một Tuple chứa tên các thuộc tính cố định ở đầu Class:
```python
class NguoiDungToiUu:
    __slots__ = ("ten", "tuoi")  # Cố định thuộc tính, loại bỏ hoàn toàn __dict__!

    def __init__(self, ten: str, tuoi: int):
        self.ten = ten
        self.tuoi = tuoi
```
> [!TIP]
> Trong Python hiện đại (3.10+), bạn có thể kết hợp cực kỳ đẹp mắt với `@dataclass`:
> ```python
> from dataclasses import dataclass
> 
> @dataclass(slots=True)
> class NguoiDungDataclass:
>     ten: str
>     tuoi: int
> ```

### 2.2. Bảng so sánh Lớp Thường vs Lớp có `__slots__`

| Tiêu chí | Lớp thông thường (`__dict__`) | Lớp tối ưu (`__slots__`) |
| :--- | :--- | :--- |
| **Cơ chế lưu trữ** | Dictionary băm linh hoạt | Mảng con trỏ C cố định (C-level Array) |
| **Tiêu tốn RAM / đối tượng** | ~100 - 200 Bytes (tùy phiên bản CPython) | ~48 - 64 Bytes (**Giảm ~35% - 60% RAM**) |
| **Tốc độ truy cập thuộc tính** | Nhanh | **Nhanh hơn 15% - 20%** vì truy cập chỉ số trực tiếp |
| **Thêm thuộc tính linh hoạt** | Thoải mái gán thuộc tính mới | Bị chặn, chỉ được dùng các trường đã định nghĩa |

### 2.3. Thư viện chuẩn `tracemalloc`
`tracemalloc` là "chiếc máy ảnh X-quang" tích hợp sẵn trong Python giúp đo lường bộ nhớ RAM:
- `tracemalloc.start()`: Bắt đầu theo dõi cấp phát bộ nhớ.
- `tracemalloc.get_traced_memory()`: Trả về `(current, peak)` - bộ nhớ hiện tại và bộ nhớ đỉnh điểm (tính bằng byte).
- `tracemalloc.take_snapshot()`: Chụp một bức ảnh chi tiết từng dòng code đang ngốn bao nhiêu RAM.
- `tracemalloc.stop()`: Dừng theo dõi và giải phóng tài nguyên.

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn triển khai hoàn chỉnh trong file [01_slots_va_tracemalloc_tiet_kiem_ram.py](01_slots_va_tracemalloc_tiet_kiem_ram.py):

```python
import tracemalloc

class DiemToaDoThuong:
    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

class DiemToaDoToiUu:
    __slots__ = ("x", "y", "z")

    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

def so_sanh_bo_nho(so_luong: int = 100_000):
    # Đo lớp thường
    tracemalloc.start()
    ds_thuong = [DiemToaDoThuong(1.0, 2.0, 3.0) for _ in range(so_luong)]
    ram_thuong, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del ds_thuong

    # Đo lớp có __slots__
    tracemalloc.start()
    ds_toiuu = [DiemToaDoToiUu(1.0, 2.0, 3.0) for _ in range(so_luong)]
    ram_toiuu, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del ds_toiuu

    return ram_thuong, ram_toiuu
```

### Chạy file thực thi:
```bash
python 11_Toi_Uu_Hieu_Nang_Va_Bo_Nho/01_slots_va_tracemalloc_tiet_kiem_ram.py
```

### Kết quả hiển thị thực tế (trên Python 3.15.2):
```text
======================================================================
📘 BÀI 11_01: TỐI ƯU HÓA BỘ NHỚ RAM VỚI __SLOTS__ VÀ TRACEMALLOC
======================================================================

--- 1. ĐO ĐẠC BỘ NHỚ VỚI TRACEMALLOC VÀ __SLOTS__ ---
--- INPUT ---: Khởi tạo 100,000 đối tượng DiemToaDo
--- OUTPUT ---:
  * Bộ nhớ DiemToaDoThuong: 9.92 MB
  * Bộ nhớ DiemToaDoToiUu : 6.10 MB
  🚀 Tiết kiệm được: 38.5% RAM nhờ __slots__!

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

> [!NOTE]
> Từ CPython 3.11+ đến 3.15, đối tượng thường đã được tối ưu bộ nhớ nhờ cơ chế **inline / shared-key `__dict__`** (nên lớp thường giảm từ ~15 MB xuống ~9.9 MB). Tuy vậy, `__slots__` vẫn tiết kiệm ~35–40% RAM và truy cập thuộc tính nhanh hơn — cực kỳ đáng giá khi xử lý hàng triệu bản ghi!

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Cố tình gán thuộc tính mới không có trong `__slots__`
```python
p = DiemToaDoToiUu(1.0, 2.0, 3.0)
p.mau_sac = "do"  
# ❌ LẬP TỨC VĂNG LỖI: AttributeError: 'DiemToaDoToiUu' object has no attribute 'mau_sac'
```
*Lưu ý:* Nếu bắt buộc muốn đối tượng vừa tiết kiệm RAM cho các trường chính, vừa có thể gán linh hoạt một vài thuộc tính động, bạn phải khai báo thêm `"__dict__"` vào tuple `__slots__ = ("x", "y", "z", "__dict__")`.

### ⚠️ Bẫy 2: Bẫy Kế thừa (Inheritance) làm mất tác dụng của `__slots__`
Nếu lớp cha có `__slots__`, nhưng lớp con kế thừa lại **không khai báo `__slots__`**, Python sẽ **tự động cấp phát lại `__dict__` cho lớp con**!
```python
class Cha:
    __slots__ = ("x",)

class Con(Cha):
    pass  # ❌ Nguy hiểm: Con vẫn sinh ra __dict__, làm mất sạch lợi ích tiết kiệm RAM của Cha!

class ConToiUu(Cha):
    __slots__ = ("y",)  # ✅ ĐÚNG: Lớp con khai báo thêm trường của riêng nó
```

### ⚠️ Bẫy 3: Quên gọi `tracemalloc.stop()`
Nếu bật `tracemalloc.start()` rồi quên gọi `stop()`, Python sẽ liên tục ghi nhật ký toàn bộ các dòng code cấp phát RAM trong suốt vòng đời của chương trình, gây chậm hiệu năng ứng dụng.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Kết hợp `@dataclass(slots=True)` để quản lý 500,000 giao dịch ngân hàng
Hãy tạo một lớp `GiaoDich` bằng `@dataclass(slots=True)` gồm: `ma_gd: str`, `so_tien: float`, `thoi_gian: str`. Tạo 500,000 giao dịch và đo đạc bộ nhớ bằng `tracemalloc`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
from dataclasses import dataclass
import tracemalloc

@dataclass(slots=True)
class GiaoDich:
    ma_gd: str
    so_tien: float
    thoi_gian: str

# Chạy thử đo bộ nhớ:
tracemalloc.start()
danh_sach_gd = [
    GiaoDich(f"TXN_{i}", 150_000.0, "2026-11-10 10:00:00") 
    for i in range(500_000)
]
ram_dung, _ = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"500k giao dịch Dataclass slots=True chỉ tốn: {ram_dung / (1024*1024):.2f} MB RAM")
```
</details>

---

### 📌 Bài tập 2: Dùng `take_snapshot()` để chỉ điểm Top 3 dòng code ngốn nhiều RAM nhất
Hãy viết hàm chụp snapshot của `tracemalloc` và in ra 3 dòng code cấp phát nhiều bộ nhớ nhất theo file và số dòng (`lineno`).

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import tracemalloc

tracemalloc.start()

# Đoạn code mô phỏng cấp phát bộ nhớ
danh_sach_lon = [f"du_lieu_{i}" for i in range(200_000)]
tu_dien_lon = {i: i * 2 for i in range(100_000)}

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics("lineno")

print("Top 3 dòng code chiếm RAM nhiều nhất:")
for stat in top_stats[:3]:
    print(f"  * {stat}")

tracemalloc.stop()
```
</details>

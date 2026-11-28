# 🧭 BÀI 08: PHẠM VI BIẾN (SCOPE), ĐỆ QUY, HÀM LAMBDA VÀ SẮP XẾP VỚI SORTED

> **Góc nhìn người học**: Bạn hãy tưởng tượng quy tắc phạm vi biến trong Python giống như **vòng tròn quan hệ gia đình**: đồ dùng trong phòng riêng của bạn (Local) thì người ngoài không tự tiện vào lấy được, nhưng khi bạn ở trong phòng cần tìm đồ, bạn sẽ tìm trong phòng mình trước ➔ nếu không thấy sẽ ra phòng khách gia đình (Enclosing) ➔ ra ngoài đường của xã hội (Global) ➔ và cuối cùng là luật pháp tự nhiên của tạo hóa (Built-in). Đó chính là thứ tự tìm kiếm biến **L - E - G - B**!

---

## 1. Khái Niệm Là Gì & Tại Sao Đời Thực Lại Cần Nó?

Khi dự án của bạn phát triển từ vài chục dòng code lên hàng ngàn dòng, bạn sẽ gặp 4 vấn đề lớn:
1. **Trùng tên biến**: Nếu mọi biến đều nằm chung một chỗ, việc bạn đặt tên biến `i = 0` ở hàm A sẽ vô tình đè nát biến `i` của hàm B. Python giải quyết việc này bằng **Phạm vi biến (Scope)**.
2. **Bài toán chia để trị**: Những bài toán như tính giai thừa, duyệt cây thư mục ổ đĩa lồng nhau nhiều tầng, tháp Hà Nội... sẽ cực kỳ rối rắm nếu viết vòng lặp `while/for`, nhưng sẽ trở nên vô cùng thanh lịch khi dùng **Đệ quy (Recursion)** - hàm tự gọi lại chính mình.
3. **Hàm dùng một lần**: Khi bạn chỉ cần một phép tính nhỏ để làm tiêu chí sắp xếp bảng điểm, việc khai báo một hàm `def` đầy đủ là quá cồng kềnh. **Hàm vô danh (Lambda)** ra đời để giải quyết bài toán này.
4. **Sắp xếp linh hoạt**: Đời thực không chỉ có sắp xếp số nguyên từ nhỏ đến lớn. Chúng ta cần sắp xếp danh sách học sinh theo điểm giảm dần, nếu điểm bằng nhau thì xếp theo thứ tự bảng chữ cái; hoặc sắp xếp chuỗi theo độ dài. Hàm `sorted()` kết hợp với tham số `key` chính là "vũ khí tối thượng".

---

## 2. Bảng Cú Pháp & Quy Tắc Cốt Lõi

### Quy tắc tìm kiếm biến LEGB:
```text
[L] Local      ➔ Biến khai báo bên trong thân hàm đang chạy
      │
[E] Enclosing  ➔ Biến nằm trong hàm cha bao quanh (hàm lồng nhau / Closure)
      │
[G] Global     ➔ Biến khai báo ở cấp cao nhất của tệp tin (.py)
      │
[B] Built-in   ➔ Các hàm dựng sẵn của Python (len, print, range, int, max...)
```

| Cú pháp / Từ khóa | Ý nghĩa & Cách dùng | Lưu ý quan trọng |
| :--- | :--- | :--- |
| `global x` | Cho phép hàm sửa đổi giá trị của biến `x` ở phạm vi toàn cục | Hạn chế lạm dụng vì gây khó kiểm soát luồng dữ liệu |
| `nonlocal y` | Cho phép hàm con sửa giá trị biến `y` của hàm cha bao quanh nó | Thường dùng khi viết Decorator hoặc Closure |
| `def f(n): if n<=1: return 1; return n*f(n-1)` | Hàm đệ quy: luôn phải có **Điểm dừng (Base case)** | Nếu thiếu điểm dừng sẽ bị `RecursionError` |
| `@cache` / `@lru_cache(maxsize=None)` | Decorator lưu bộ nhớ đệm (memoization) cho hàm đệ quy (`@functools.cache` gọn hơn từ Python 3.9+) | Biến đệ quy Fibonacci từ chạy hàng phút xuống nano giây |
| `lambda x: x * 2` | Khai báo hàm ẩn danh nhận `x` và trả về `x * 2` | Chỉ chứa 1 biểu thức duy nhất, không chứa lệnh gán |
| `sorted(ds, key=lambda x: x[1], reverse=True)` | Sắp xếp danh sách dựa vào tiêu chí cột thứ 2, thứ tự giảm dần | Không làm thay đổi danh sách gốc `ds` |
| `map(ham, ds)` / `filter(dieu_kien, ds)` | Ánh xạ biến đổi / Lọc các phần tử thỏa mãn điều kiện | Trả về iterator, cần bọc `list(...)` để xem kết quả |
| `max(ds, key=len)` / `min(ds, key=...)` | Tìm phần tử lớn nhất/nhỏ nhất theo tiêu chí tùy biến | Cực kỳ gọn gàng thay vì viết vòng lặp tìm max |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn chạy độc lập nằm tại `08_pham_vi_bien_de_quy_lambda_sorted.py`.

### 3.1. Đệ quy có bộ nhớ đệm (Cache) đỉnh cao
```python
from functools import lru_cache

# Không có cache: tính fib(40) mất vài chục giây vì tính đi tính lại các nhánh cũ
# Thêm @lru_cache: tính fib(80) trong chớp mắt!
@lru_cache(maxsize=None)
def fib_nhanh(n: int) -> int:
    if n <= 1:
        return n
    return fib_nhanh(n - 1) + fib_nhanh(n - 2)

print("fib(80) =", fib_nhanh(80))
```
**Output tương ứng:**
```text
fib(80) = 23416728348467685
```

### 3.2. Sắp xếp đa tiêu chí với `sorted()` và `lambda`
Giả sử có danh sách sinh viên `(Tên, Điểm)`. Ta muốn sắp xếp:
1. Điểm cao hơn đứng trước (giảm dần theo điểm).
2. Nếu điểm bằng nhau thì tên đứng trước trong bảng chữ cái (tăng dần theo tên).
```python
sinh_vien = [
    ("An", 8.5),
    ("Bình", 9.0),
    ("Dũng", 9.0),
    ("Chi", 7.0),
]

# Mẹo: Dùng tuple (-điểm, tên) làm key
ket_qua = sorted(sinh_vien, key=lambda sv: (-sv[1], sv[0]))
print("Xếp hạng:", ket_qua)
```
**Output tương ứng:**
```text
Xếp hạng: [('Bình', 9.0), ('Dũng', 9.0), ('An', 8.5), ('Chi', 7.0)]
```
*(Bình và Dũng cùng 9.0 điểm, nhưng Bình đứng trước Dũng vì vần B đứng trước vần D!)*

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Sửa biến toàn cục mà quên khai báo `global`
```python
dem = 0

def tang_dem():
    # Python thấy có lệnh gán 'dem = ...' trong thân hàm
    # nên nó mặc định 'dem' là biến CỤC BỘ (Local)!
    # Khi nó đọc 'dem + 1' ở vế phải, biến cục bộ chưa có giá trị -> Văng lỗi!
    dem = dem + 1 

# Bắn lỗi: UnboundLocalError: cannot access local variable 'dem' where it is not associated with a value
```
- **Cách sửa đúng**: Thêm dòng `global dem` ở đầu hàm nếu thực sự cần sửa biến ngoài.

### ⚠️ Bẫy 2: Đệ quy vô tận vượt quá giới hạn ngăn xếp (Stack Overflow)
```python
def dem_nguoc(n):
    # Quên mất điều kiện dừng (if n <= 0: return)
    print(n)
    return dem_nguoc(n - 1)

# Chạy một lúc sẽ văng lỗi:
# RecursionError: maximum recursion depth exceeded while calling a Python object
```
Mặc định Python chỉ cho phép đệ quy sâu khoảng **1000 tầng** để bảo vệ RAM của máy tính. Luôn đảm bảo hàm đệ quy có bước dừng rõ ràng!

### ⚠️ Bẫy 3: Nhầm lẫn giữa `ds.sort()` và `sorted(ds)`
- `ds.sort()`: Sửa trực tiếp danh sách `ds` ban đầu, trả về giá trị `None`! Nếu bạn viết `kq = ds.sort()` thì biến `kq` sẽ mang giá trị `None`.
- `sorted(ds)`: Giữ nguyên danh sách gốc, tạo ra và trả về một danh sách mới toanh đã được sắp xếp.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tính tổng các chữ số bằng đệ quy
Viết hàm `tong_chu_so(n: int) -> int` bằng đệ quy để tính tổng các chữ số của một số nguyên dương.
Ví dụ: `tong_chu_so(1234) = 1 + 2 + 3 + 4 = 10`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def tong_chu_so(n: int) -> int:
    # Điểm dừng: nếu chỉ còn 1 chữ số (< 10)
    if n < 10:
        return n
    # Bước đệ quy: lấy chữ số cuối cùng (n % 10) cộng với tổng các chữ số còn lại (n // 10)
    return (n % 10) + tong_chu_so(n // 10)

print(tong_chu_so(1234))  # Output: 10
print(tong_chu_so(999))   # Output: 27
```
</details>

---

### 📝 Bài tập 2: Sắp xếp danh mục giỏ hàng thương mại điện tử
Cho danh sách các món hàng trong giỏ:
```python
gio_hang = [
    {"ten": "Chuột không dây", "gia": 250000, "so_luong": 2},
    {"ten": "Bàn phím cơ",    "gia": 1200000, "so_luong": 1},
    {"ten": "Lót chuột",       "gia": 50000, "so_luong": 3},
    {"ten": "Tai nghe",        "gia": 600000, "so_luong": 2},
]
```
Hãy dùng hàm `sorted()` và `lambda` để sắp xếp giỏ hàng theo **Tổng thành tiền (`gia * so_luong`) giảm dần**.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
gio_hang = [
    {"ten": "Chuột không dây", "gia": 250000, "so_luong": 2},   # 500k
    {"ten": "Bàn phím cơ",    "gia": 1200000, "so_luong": 1},  # 1200k
    {"ten": "Lót chuột",       "gia": 50000, "so_luong": 3},    # 150k
    {"ten": "Tai nghe",        "gia": 600000, "so_luong": 2},   # 1200k
]

# Sắp xếp theo tổng tiền giảm dần
sap_xep = sorted(gio_hang, key=lambda mon: mon["gia"] * mon["so_luong"], reverse=True)

for mon in sap_xep:
    tong_tien = mon["gia"] * mon["so_luong"]
    print(f"- {mon['ten']:<18}: {tong_tien:>10,} VND")
```
</details>

---

### 📝 Bài tập 3: Lọc và tăng giá sản phẩm với `filter` và `map`
Cho danh sách giá tiền: `bang_gia = [100, 250, 40, 80, 500, 30]`.
Hãy dùng `filter` để chỉ lấy các sản phẩm có giá từ `100` trở lên, sau đó dùng `map` để áp dụng thuế VAT 10% (nhân với 1.1) cho các sản phẩm đó. Trả về kết quả dưới dạng danh sách `list`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
bang_gia = [100, 250, 40, 80, 500, 30]

# Cách 1: Dùng map và filter kết hợp lambda
gia_lon = filter(lambda x: x >= 100, bang_gia)
gia_vat = list(map(lambda x: round(x * 1.1, 1), gia_lon))
print("Kết quả:", gia_vat) # [110.0, 275.0, 550.0]

# Cách 2 (Khuyên dùng trong thực tế Python hiện đại): List Comprehension
gia_vat_2 = [round(x * 1.1, 1) for x in bang_gia if x >= 100]
print("Bằng Comprehension:", gia_vat_2) # [110.0, 275.0, 550.0]
```
</details>


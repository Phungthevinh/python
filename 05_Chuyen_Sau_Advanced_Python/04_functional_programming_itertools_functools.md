# 📘 BÀI 04: LẬP TRÌNH HÀM VỚI ITERTOOLS VÀ FUNCTOOLS

---

## 🎯 Góc Nhìn Người Học: Xưởng Gia Công Tinh Gọn

Trong lập trình mệnh lệnh truyền thống, bạn thường tạo biến, thay đổi giá trị bằng vòng lặp, cập nhật mảng liên tục. Nhưng trong **Lập trình hàm (Functional Programming)**:
- **Hàm thuần khiết (Pure Function)**: Giống như một chiếc máy ép nước mía: đưa vào 1 cây mía luôn cho ra đúng 1 ly nước mía. Máy không tự ý làm bẩn bàn xung quanh (không có tác dụng phụ / side-effect), và không làm thay đổi cây mía của người khác.
- **Module `functools`**: Giống như **bộ não ghi nhớ và máy tinh chỉnh**:
  - Ghi nhớ kết quả đã tính để không bao giờ phải tính lại lần 2 (`@cache`).
  - Tinh chỉnh sẵn các nút bấm của máy cho từng khách hàng quen (`partial`).
  - Ép dồn nhiều nguyên liệu thành một giọt tinh chất cuối cùng (`reduce`).
- **Module `itertools`**: Giống như **hộp đồ nghề cơ khí vạn năng**: tạo bánh răng quay vô tận (`count`, `cycle`), ghép nối các ống dẫn (`chain`), gom nhóm phân loại tự động (`groupby`), và thử tất cả các cách ghép nối sản phẩm (`product`, `combinations`).

---

## 1. So Sánh: List Comprehension vs `map()` / `filter()`

| Tiêu chí | `map()` / `filter()` | List / Gen Comprehension | Lời khuyên chuẩn Pythonic |
| :--- | :--- | :--- | :--- |
| **Cú pháp** | `map(func, ds)` | `[func(x) for x in ds]` | List comprehension dễ đọc hơn với biểu thức phức tạp |
| **Đánh giá** | Trả về Iterator lười (Lazy) | List comp tính ngay; Gen comp `(...)` lười | Dùng Gen comp khi cần tiết kiệm RAM |
| **Kết hợp** | Dễ kết hợp với `functools.partial` | Trực quan hơn khi có nhiều điều kiện `if` | Ưu tiên List/Gen Comprehension cho phong cách Python hiện đại |

---

## 2. Tối Ưu Hóa Thuật Toán Với `functools.cache` & `lru_cache`

Hãy xem bài toán tính số Fibonacci bằng đệ quy:
```python
def fib(n):
    if n < 2: return n
    return fib(n - 1) + fib(n - 2)
```
- Khi tính `fib(40)`, cùng một giá trị như `fib(5)` bị tính lại hàng triệu lần, khiến máy tính bị đơ hàng phút.
- Thêm `@functools.cache`: Python tự động lưu một cuốn sổ tra cứu (Hash Map). Khi gặp lại số đã tính, Python trả kết quả ngay trong **O(1)**!

```python
import functools

@functools.cache  # Hoặc @functools.lru_cache(maxsize=128) để giới hạn số lượng cache
def fib(n: int) -> int:
    if n < 2: return n
    return fib(n - 1) + fib(n - 2)

print(fib(50))  # 12,586,269,025 (Chạy xong trong 0.0001 giây!)
print(fib.cache_info())  # CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)
```

> [!WARNING]
> Chỉ dùng `@cache` cho các hàm **thuần khiết (Pure function)** và các tham số phải là kiểu dữ liệu có thể băm (Hashable types như `int`, `str`, `tuple`, `frozenset`, hoặc `frozendict` built-in mới của Python 3.15). Tuyệt đối không dùng cho hàm nhận trực tiếp `list` hoặc `dict` thường!

---

## 3. Cố Định Tham Số Với `functools.partial`

`partial` cho phép bạn "đóng băng" một vài tham số của một hàm có sẵn để tạo ra một hàm mới gọn gàng hơn:

```python
import functools

def tinh_thue(gia: float, vat: float) -> float:
    return gia * (1 + vat)

# Tạo nhanh 2 hàm chuyên biệt không cần viết lại def:
tinh_vat_10 = functools.partial(tinh_thue, vat=0.10)
tinh_vat_8  = functools.partial(tinh_thue, vat=0.08)

print(tinh_vat_10(100_000))  # 110,000.0
```

---

## 4. Hộp Đồ Nghề `itertools` Cốt Lõi

| Hàm trong `itertools` | Ý nghĩa hoạt động | Ví dụ đầu vào -> Đầu ra |
| :--- | :--- | :--- |
| `chain(*iterables)` | Nối nhiều danh sách lại thành một luồng duyệt liên tục | `chain([1, 2], [3, 4])` -> `1, 2, 3, 4` |
| `product(*iterables)` | Tích Descartes (ghép cặp từng phần tử của tập A với tập B) | `product(['A', 'B'], [1, 2])` -> `(A,1), (A,2), (B,1), (B,2)` |
| `combinations(iterable, r)` | Chọn r phần tử từ n phần tử (không phân biệt thứ tự) | `combinations(['A', 'B', 'C'], 2)` -> `(A,B), (A,C), (B,C)` |
| `permutations(iterable, r)` | Hoán vị chọn r phần tử (có phân biệt thứ tự) | `permutations(['A', 'B'], 2)` -> `(A,B), (B,A)` |
| `islice(iterable, n)` | Cắt lát lười từ một Iterator (kể cả Iterator vô hạn) | `islice(count(10), 3)` -> `10, 11, 12` |
| `batched(iterable, n)` | Chia luồng thành từng lô (batch) có kích thước `n` (Python 3.12+) | `batched([1, 2, 3, 4, 5], 2)` -> `(1, 2), (3, 4), (5,)` |
| `groupby(iterable, key)` | Gom nhóm các phần tử liên tiếp có cùng giá trị khóa `key` | ⚠️ **BẮT BUỘC dữ liệu phải được `sorted()` trước!** |

### Kết quả hiển thị khi chạy `python 04_functional_programming_itertools_functools.py`:
```text
--- 1. MEMOIZATION VỚI @FUNCTOOLS.CACHE ---
  * Fibonacci(50) = 12,586,269,025
  * Thông tin cache hit/miss: CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)

--- 2. CỐ ĐỊNH THAM SỐ (PARTIAL) VÀ TÍCH LŨY (REDUCE) ---
  * Giá sau thuế VAT 10%: 550,000 VND
  * Giá sau thuế VAT 8% : 540,000 VND
  * Tích lũy phép nhân 2*3*4*5 (reduce): 120

--- 3. CÔNG CỤ TỔ HỢP VÀ GOM NHÓM ITERTOOLS ---
  * itertools.chain([1, 2, 3], [4, 5, 6]) -> [1, 2, 3, 4, 5, 6]
  * itertools.batched([1..7], 3) -> [(1, 2, 3), (4, 5, 6), (7,)]
  * itertools.groupby (Nhóm doanh thu theo vùng miền sau khi sorted):
    - Miền Bắc: Tổng doanh thu = 300 triệu VND
    - Miền Nam: Tổng doanh thu = 450 triệu VND
```

---

## 5. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Quên sắp xếp dữ liệu trước khi dùng `itertools.groupby()`
Khác với mệnh đề `GROUP BY` trong SQL, hàm `itertools.groupby()` chỉ gom nhóm các phần tử **nằm liền kề nhau**. Nếu mảng chưa được sắp xếp, các nhóm sẽ bị vỡ vụn!
```python
# ❌ SAI:
du_lieu = ["A", "B", "A"]
# groupby sẽ tạo thành 3 nhóm: ['A'], ['B'], ['A']!

# ✅ ĐÚNG:
du_lieu_sorted = sorted(du_lieu)
# groupby gom thành 2 nhóm chuẩn: ['A', 'A'] và ['B']!
```

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tạo lịch trực nhật cho các thành viên trong tuần
Sử dụng `itertools.cycle` để tạo một lịch trực nhật tuần hoàn cho 3 người `["An", "Bình", "Cường"]` qua 7 ngày trong tuần.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import itertools

nguoi = ["An", "Bình", "Cường"]
cac_ngay = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ Nhật"]

vong_quay = itertools.cycle(nguoi)
lich_truc = {ngay: next(vong_quay) for ngay in cac_ngay}

for ngay, ai in lich_truc.items():
    print(f"{ngay}: {ai}")
```
</details>

---

### 📝 Bài tập 2: Rút gọn mảng tìm phần tử lớn nhất với `functools.reduce`
Sử dụng `functools.reduce` để tìm giá trị lớn nhất trong danh sách số nguyên mà không dùng hàm `max()` có sẵn.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import functools

ds_so = [42, 17, 89, 5, 63, 88]

so_lon_nhat = functools.reduce(
    lambda acc, x: x if x > acc else acc,
    ds_so
)
print("Số lớn nhất:", so_lon_nhat)  # 89
```
</details>

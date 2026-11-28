# 📘 BÀI 01: ITERATOR VÀ GENERATOR (XỬ LÝ DỮ LIỆU KHỦNG VỚI BỘ NHỚ SIÊU TIẾT KIỆM)

---

## 🎯 Góc Nhìn Người Học: Cuốn Sách Và Chiếc Dấu Trang

Khi mới học Python, bạn đã quen thuộc với việc duyệt qua danh sách bằng vòng lặp `for item in danh_sach:`. Nhưng điều gì thực sự xảy ra bên dưới "nắp capo" của Python?

Hãy tưởng tượng một hình ảnh đời thực:
- **Iterable (Vật chứa duyệt được)**: Giống như **một cuốn tiểu thuyết dày 1,000 trang**. Cuốn sách nằm yên trên giá, nó chứa toàn bộ các trang chữ nhưng bản thân nó không tự lật trang được. Ví dụ trong Python: `list`, `tuple`, `str`, `dict`, `set`.
- **Iterator (Con trỏ duyệt)**: Giống như **chiếc ngón tay hoặc chiếc dấu trang** của bạn. Dấu trang nhớ chính xác bạn đang đọc đến trang mấy, và mỗi lần bạn nói "Trang tiếp theo!" (`next()`), nó lật sang đúng 1 trang kế tiếp.
- **Generator (Máy in theo yêu cầu / Vòi nước nhỏ giọt)**: Thay vì in sẵn cả triệu cuốn sách chất đầy phòng kho (List ngốn hàng Gigabyte RAM), Generator là một chiếc máy in kỳ diệu: khi nào độc giả cần đọc câu tiếp theo, máy mới in đúng 1 câu ra giấy rồi tạm dừng (`yield`)!

---

## 1. Khái Niệm Cốt Lõi: Iterable vs Iterator

| Tiêu chí | Iterable (Vật chứa duyệt được) | Iterator (Con trỏ duyệt) |
| :--- | :--- | :--- |
| **Định nghĩa** | Đối tượng có khả năng trả về một Iterator | Đối tượng đại diện cho dòng dữ liệu, lấy từng phần tử |
| **Phương thức bắt buộc** | Có `__iter__()` (hoặc `__getitem__()`) | Có cả `__iter__()` VÀ `__next__()` |
| **Số lần duyệt** | Duyệt lại bao nhiêu lần tùy thích (như list) | **Chỉ duyệt được 1 lần duy nhất** (bị kiệt sức - exhausted) |
| **Ví dụ điển hình** | `[1, 2, 3]`, `"hello"`, `{"a": 1}` | Kết quả của `iter([1, 2, 3])`, generator object |

### Vòng lặp `for` hoạt động thế nào dưới nắp capo?
Khi bạn viết:
```python
for x in [1, 2, 3]:
    print(x)
```
Python thực chất âm thầm thực hiện đoạn mã sau:
```python
con_tro = iter([1, 2, 3])  # 1. Gọi __iter__() để lấy Iterator
while True:
    try:
        x = next(con_tro)  # 2. Gọi __next__() để lấy phần tử tiếp theo
        print(x)
    except StopIteration:  # 3. Khi hết phần tử, bắt ngoại lệ và thoát
        break
```

---

## 2. Tự Tạo Iterator Chuẩn (Iteration Protocol)

Một lớp muốn trở thành Iterator hợp lệ cần cài đặt 2 phương thức đặc biệt:
1. `__iter__(self)`: Trả về chính đối tượng đó (`return self`).
2. `__next__(self)`: Tính toán và trả về phần tử tiếp theo. Khi đạt tới giới hạn, ném ra ngoại lệ `raise StopIteration`.

```python
class DemNguoc:
    """Iterator đếm ngược từ n về 1."""
    def __init__(self, bat_dau: int):
        self.hien_tai = bat_dau

    def __iter__(self):
        return self

    def __next__(self):
        if self.hien_tai <= 0:
            raise StopIteration
        gia_tri = self.hien_tai
        self.hien_tai -= 1
        return gia_tri

# Sử dụng:
for so in DemNguoc(3):
    print(so) # 3 -> 2 -> 1
```

---

## 3. Generator & Từ Khóa `yield`: Đánh Giá Lười (Lazy Evaluation)

Việc viết một class có `__iter__` và `__next__` khá dài dòng. Python cung cấp **Generator** để làm điều tương tự chỉ với một hàm thông thường chứa từ khóa `yield`.

### `yield` khác gì `return`?
- **`return`**: Trả về kết quả và **hủy toàn bộ trạng thái của hàm** (hàm kết thúc vĩnh viễn).
- **`yield`**: Đưa ra một giá trị rồi **đóng băng (Pause) trạng thái hàm** tại dòng đó (giữ nguyên biến cục bộ, con trỏ lệnh). Khi có yêu cầu lấy số tiếp theo qua `next()`, hàm **thức dậy chạy tiếp ngay sau dòng `yield`**!

```python
def sinh_so():
    print("Bước 1")
    yield 10
    print("Bước 2")
    yield 20

gen = sinh_so()
print(next(gen))  # In "Bước 1" rồi trả về 10, tạm dừng
print(next(gen))  # In "Bước 2" rồi trả về 20, tạm dừng
```

### Từ khóa `yield from` (Uỷ quyền sinh dữ liệu):
Khi cần duyệt qua các danh sách hoặc generator con, `yield from` giúp code ngắn gọn và trong sáng hơn rất nhiều:

```python
def ghep_du_lieu(ds1, ds2):
    # Thay vì dùng 2 vòng for:
    yield from ds1
    yield from ds2
```

---

## 4. So Sánh Mức Tiêu Hao Bộ Nhớ RAM Thực Tế

Hãy so sánh việc tạo 1,000,000 số nguyên bằng List Comprehension `[...]` và Generator Expression `(...)`:

```python
import sys

so_phan_tu = 1_000_000

# List: Nạp toàn bộ 1 triệu số vào RAM ngay lập tức
ds_list = [i for i in range(so_phan_tu)]

# Generator: Chưa tính toán gì cả, chỉ sinh ra khi được hỏi
ds_gen = (i for i in range(so_phan_tu))

ram_list = sys.getsizeof(ds_list)
ram_gen = sys.getsizeof(ds_gen)
print(f"Kích thước List     : {ram_list:>10,} bytes (~{ram_list / (1024*1024):.2f} MB)")
print(f"Kích thước Generator: {ram_gen:>10,} bytes (~{ram_gen / 1024:.2f} KB)")
```

> [!TIP]
> **Quy tắc bỏ túi:** Khi làm việc với tập dữ liệu lớn (đọc file log vài chục GB, truy vấn hàng triệu bản ghi từ cơ sở dữ liệu), hãy luôn ưu tiên dùng Generator để tránh sập ứng dụng vì lỗi `MemoryError`!

---

## 5. Data Stream Pipeline: Ghép Nối Dây Chuyền Xử Lý O(1) RAM

Bạn có thể kết hợp nhiều generator với nhau như những mắt xích của một đường ống dẫn nước (Pipeline). Mỗi phần tử chảy qua từng công đoạn một, không bao giờ gom thành mảng lớn trong RAM:

```mermaid
flowchart LR
    A["Nguồn: 1, 2, 3, 4, 5..."] --> B["Lọc: Chỉ lấy số chẵn"]
    B --> C["Nhân đôi: x * 2"]
    C --> D["Đầu ra: 4, 8, 12..."]
```

```python
def nguon(n):
    for i in range(1, n + 1):
        yield i

def loc_chan(dong):
    for x in dong:
        if x % 2 == 0:
            yield x

def nhan_doi(dong):
    for x in dong:
        yield x * 2

# Ghép dây chuyền:
duong_ong = nhan_doi(loc_chan(nguon(10)))
print(list(duong_ong))  # [4, 8, 12, 16, 20]
```

---

## 6. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Iterator bị "kiệt sức" (Exhaustion)
Iterator chỉ có thể duyệt qua một lần duy nhất. Sau khi duyệt hết, các lần gọi tiếp theo sẽ trả về rỗng:
```python
gen = (x for x in [1, 2, 3])
print(list(gen))  # [1, 2, 3]
print(list(gen))  # [] - RỖNG! Vì con trỏ đã đi tới cuối cùng!
```
- **Khắc phục**: Nếu cần duyệt nhiều lần, hãy giữ nguyên dữ liệu gốc ở dạng `list` hoặc tạo mới generator.

### ⚠️ Bẫy 2: Gọi hàm Generator mà quên lặp
Hàm chứa `yield` khi gọi sẽ trả về một `<generator object>` chứ chưa thực thi dòng code nào bên trong cho đến khi bạn gọi `next()` hoặc dùng vòng `for`.

---

## 7. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Đọc file log dung lượng khủng từng dòng
Viết một hàm generator `doc_file_log(duong_dan)` đọc từng dòng của một file text, loại bỏ khoảng trắng thừa ở hai đầu dòng và bỏ qua các dòng trống hoặc dòng bắt đầu bằng ký tự `#` (dòng ghi chú).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def doc_file_log(duong_dan: str):
    with open(duong_dan, "r", encoding="utf-8") as f:
        for dong in f:  # File object trong Python chính là một Iterator đọc từng dòng!
            dong_sach = dong.strip()
            if dong_sach and not dong_sach.startswith("#"):
                yield dong_sach
```
</details>

---

### 📝 Bài tập 2: Tự viết lại hàm `my_range(start, stop, step)` bằng Generator
Hãy viết một generator function tên là `my_range(start, stop, step)` hoạt động tương tự như hàm `range()` tích hợp sẵn của Python, hỗ trợ cả số thực (`float`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
def my_range(start: float, stop: float, step: float = 1.0):
    hien_tai = start
    if step > 0:
        while hien_tai < stop:
            yield hien_tai
            hien_tai += step
    elif step < 0:
        while hien_tai > stop:
            yield hien_tai
            hien_tai += step
    else:
        raise ValueError("step không được bằng 0")

# Thử nghiệm với số thực:
print(list(my_range(0.0, 1.0, 0.2)))
# Kết quả: [0.0, 0.2, 0.4, 0.6000000000000001, 0.8]
```
</details>

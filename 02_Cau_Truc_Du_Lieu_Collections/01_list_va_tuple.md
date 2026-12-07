# 📘 BÀI 01: TOÀN TẬP DANH SÁCH (LIST) VÀ BỘ KHÔNG ĐỔI (TUPLE)

> **Góc nhìn người học**: Bạn hãy tưởng tượng sự khác nhau giữa **List** và **Tuple** giống như việc bạn quản lý tài sản:
> - **List (`[]`)**: Giống như **chiếc balo đựng đồ đi du lịch**. Bạn có thể nhét thêm chai nước (`append`), vứt bớt chiếc áo thừa (`remove`), hoặc sắp xếp lại thứ tự đồ đạc trong balo (`sort`). Nó cực kỳ linh hoạt và co giãn (Mutable).
> - **Tuple (`()`)**: Giống như **khối bê tông đúc sẵn hoặc bức tượng thạch cao niêm phong**. Một khi đã đổ khuôn xong, bạn **vĩnh viễn không thể nhét thêm hay đục đẽo bớt phần tử nào ra** (Immutable). Bù lại, vì đã cố định kích thước, Tuple tốn ít bộ nhớ RAM hơn và chạy nhanh hơn List từ 15-20%!

---

## 1. Khái Niệm Là Gì & Khi Nào Dùng List, Khi Nào Dùng Tuple?

Trong lập trình Python, 90% dữ liệu tuần tự bạn gặp sẽ nằm ở List hoặc Tuple:
1. **Dùng List (`[]`) khi**: Bạn cần một tập hợp các phần tử đồng nhất có thể **thay đổi theo thời gian** (ví dụ: giỏ hàng mua sắm, danh sách sinh viên đang nộp bài, các tác vụ cần xử lý trong hàng đợi).
2. **Dùng Tuple (`()`) khi**: Bạn cần lưu trữ một cấu trúc dữ liệu **cố định không bao giờ được phép sai lệch** (ví dụ: tọa độ địa lý `(kinh_do, vi_do)`, mã màu `RGB = (255, 128, 0)`, thông tin cấu hình `(host, port)`).
3. **Làm khóa từ điển (Dictionary Keys)**: Vì Tuple là bất biến nên nó có mã băm (Hashable), bạn có thể dùng `(x, y)` làm khóa trong Dictionary. Ngược lại, List **không thể làm khóa** vì nội dung của nó có thể bị biến đổi bất cứ lúc nào!

---

## 2. Bảng Cú Pháp & Toàn Bộ 11 Phương Thức Cốt Lõi

### Bảng so sánh toàn diện List vs Tuple:
| Tiêu chí | Danh sách (`list`) | Bộ không đổi (`tuple`) |
| :--- | :--- | :--- |
| **Cú pháp khai báo** | `ds = [1, 2, 3]` hoặc `list()` | `tp = (1, 2, 3)` hoặc `tuple()` |
| **Tính khả biến** | **Mutable** (Sửa, xóa, thêm tự do) | **Immutable** (Bất biến, cố định vĩnh viễn) |
| **Cú pháp 1 phần tử** | `[5]` | `(5,)` ⚠️ *(Bắt buộc phải có dấu phẩy)* |
| **Dung lượng bộ nhớ RAM** | Chiếm nhiều RAM hơn (do cấp phát dư thừa để mở rộng) | Tối ưu RAM, đọc nhanh hơn ~15-20% |
| **Làm khóa cho Dict / Set** | ❌ **Không thể** (`TypeError: unhashable type: 'list'`) | ✅ **Được phép** (nếu các phần tử con cũng hashable) |

### Toàn bộ 11 phương thức của List cần thuộc lòng:
| Phương thức | Ý nghĩa hành động | Độ phức tạp thời gian | Ví dụ code |
| :--- | :--- | :--- | :--- |
| `ds.append(x)` | Thêm phần tử `x` vào cuối danh sách | O(1) chớp mắt | `[1, 2].append(3) -> [1, 2, 3]` |
| `ds.extend(iterable)` | Ghép toàn bộ phần tử của danh sách khác vào | O(k) với k là số phần tử ghép | `[1].extend([2, 3]) -> [1, 2, 3]` |
| `ds.insert(i, x)` | Chèn `x` vào vị trí chỉ số `i` | O(n) *(chậm nếu chèn ở đầu mảng)* | `[1, 3].insert(1, 2) -> [1, 2, 3]` |
| `ds.remove(x)` | Xóa phần tử đầu tiên khớp giá trị `x` | O(n) (phải quét tìm) | Ném lỗi `ValueError` nếu không có `x` |
| `ds.pop(i=-1)` | Rút và trả về phần tử tại vị trí `i` (mặc định là cuối) | O(1) ở cuối, O(n) ở đầu | `x = ds.pop()` |
| `ds.clear()` | Xóa sạch toàn bộ phần tử, đưa về danh sách rỗng `[]` | O(n) | `ds.clear()` |
| `ds.index(x)` | Trả về vị trí (index) đầu tiên của `x` | O(n) | Ném lỗi `ValueError` nếu không tìm thấy |
| `ds.count(x)` | Đếm số lần xuất hiện của `x` | O(n) | `[1, 2, 2, 3].count(2) -> 2` |
| `ds.sort(key=..., reverse=...)` | Sắp xếp mảng **trực tiếp tại chỗ** (trả về `None`) | O(n log n) (Timsort) | `ds.sort(reverse=True)` |
| `ds.reverse()` | Đảo ngược mảng **trực tiếp tại chỗ** (trả về `None`) | O(n) | `ds.reverse()` |
| `ds.copy()` | Tạo bản sao nông (Shallow Copy) tương đương `ds[:]` | O(n) | `ds_moi = ds.copy()` |

### Phương thức của Tuple:
Tuple chỉ có duy nhất 2 phương thức:
- `tp.count(x)`: Đếm số lần xuất hiện của `x`.
- `tp.index(x)`: Tìm vị trí đầu tiên của `x`.

---

## 3. Cách Lấy Phần Tử & Các Ví Dụ Thực Tế Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `01_list_va_tuple.py`.

### 3.1. Truy xuất phần tử bằng chỉ số (Indexing)
Trong Python, cả List và Tuple đều đánh số vị trí (index) bắt đầu từ **`0`** (từ trái sang phải) và hỗ trợ chỉ số âm bắt đầu từ **`-1`** (từ phải sang trái):

```python
trai_cay = ["táo", "chuối", "cam", "xoài"]
# Index dương:  0       1       2       3
# Index âm   : -4      -3      -2      -1

print(trai_cay[0])   # "táo"  (phần tử đầu tiên)
print(trai_cay[2])   # "cam"  (phần tử thứ 3)
print(trai_cay[-1])  # "xoài" (phần tử cuối cùng - cực kỳ hay dùng!)
print(trai_cay[-2])  # "cam"  (phần tử kế cuối)

# Với Tuple cũng dùng cú pháp ngoặc vuông [] y hệt:
toa_do = (10.76, 106.66)
print(toa_do[0])     # 10.76
print(toa_do[-1])    # 106.66
```

**Truy xuất danh sách/tuple lồng nhau (Nested):**
```python
ma_tran = [
    [1, 2, 3],
    [4, 5, 6]
]
print(ma_tran[1][2]) # 6 (hàng có index 1, cột có index 2)
```

> [!WARNING]
> **Lỗi `IndexError`**: Nếu bạn truy cập vị trí không tồn tại (ví dụ `trai_cay[10]` hoặc `trai_cay[-5]`), Python sẽ báo lỗi `IndexError: list index out of range`. Hãy kiểm tra độ dài bằng `len(trai_cay)` trước khi lấy nếu không chắc chắn.

### 3.2. Kỹ thuật cắt lát mảng (Slicing) siêu cấp `[start:stop:step]`
Slicing giúp bạn lấy ra **một đoạn nhiều phần tử** (trả về một List mới nếu gốc là List, hoặc Tuple mới nếu gốc là Tuple) mà không làm thay đổi dữ liệu gốc. Lưu ý: phần tử tại `stop` sẽ **không** được lấy (nửa khoảng `[start, stop)`).
```python
ds = [10, 20, 30, 40, 50, 60, 70, 80]
# Vị trí dương:  0   1   2   3   4   5   6   7
# Vị trí âm   : -8  -7  -6  -5  -4  -3  -2  -1

print("Lấy từ index 2 đến trước 6 :", ds[2:6])  # [30, 40, 50, 60]
print("Lấy từ đầu đến trước index 3 :", ds[:3])   # [10, 20, 30]
print("Nhảy cóc bước 2 (bỏ cách 1) :", ds[::2])  # [10, 30, 50, 70]
print("Đảo ngược danh sách cực nhanh :", ds[::-1]) # [80, 70, 60, 50, 40, 30, 20, 10]
print("Lấy 3 phần tử cuối cùng     :", ds[-3:])  # [60, 70, 80]
```

### 3.3. Giải nén phần tử (Unpacking & Extended Unpacking)
Bạn có thể "bóc tách" trực tiếp các phần tử ra nhiều biến cùng lúc:
```python
# 1. Unpacking cơ bản (số biến phải khớp đúng số phần tử)
rgb = (255, 128, 0)
red, green, blue = rgb
print(red, green, blue) # 255 128 0

# 2. Extended Unpacking với dấu * (thu gom phần còn lại)
bang_diem = (10, 9, 8, 7, 6, 9)

# Ta muốn lấy điểm đầu tiên, điểm cuối cùng, và toàn bộ điểm ở giữa
dau, *giua, cuoi = bang_diem
print(f"Điểm đầu: {dau} | Điểm giữa: {giua} | Điểm cuối: {cuoi}")
# giua tự động thu gom các phần tử còn lại thành một List: [9, 8, 7, 6]

# 3. Giải nén (trải) phần tử vào trong List / Tuple mới (PEP 448)
# Khác với vế trái dấu `=` (gom phần tử), dấu `*` ở vế phải dùng để "bung" từng phần tử ra cùng cấp!
target_word = "apple"
distractors = ["banana", "cherry", "orange"]

# ❌ Nếu KHÔNG có dấu * (tạo ra list lồng bên trong list):
loi = [target_word, distractors]
print("Không có * :", loi)           # ['apple', ['banana', 'cherry', 'orange']] -> Sai cấu trúc!

# ✅ Khi CÓ dấu * (giải nén từng phần tử ra cùng cấp):
chosen_words = [target_word, *distractors]
print("Có dấu *   :", chosen_words)  # ['apple', 'banana', 'cherry', 'orange'] -> List phẳng 4 phần tử!

# Tương tự khi ghép nhiều List/Tuple thành một List hoặc Tuple phẳng:
a = [1, 2]
b = (3, 4)
gop_list = [*a, *b, 5]     # [1, 2, 3, 4, 5]
gop_tuple = (*a, *b, 5)    # (1, 2, 3, 4, 5)
```

### 3.4. Rút phần tử ra khỏi List với `pop()` (Lấy và Xóa)
Khác với Indexing (`ds[i]`) chỉ **đọc** giá trị và giữ nguyên danh sách, `ds.pop(i)` sẽ **rút hẳn phần tử** tại vị trí `i` ra khỏi List (mặc định là phần tử cuối cùng nếu không truyền `i`):
```python
hang_doi = ["Khách A", "Khách B", "Khách C"]
nguoi_dau = hang_doi.pop(0)   # Rút phần tử đầu tiên
print("Đang phục vụ:", nguoi_dau) # Khách A
print("Còn lại     :", hang_doi)  # ['Khách B', 'Khách C']
```
*(Lưu ý: Tuple là bất biến nên **không** có phương thức `pop()`.)*

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Khởi tạo Tuple có 1 phần tử nhưng quên dấu phẩy
```python
# ❌ LỖI RẤT PHỔ BIẾN:
a = (5)
print(type(a)) # <class 'int'> ! Không phải Tuple! Vì Python hiểu ngoặc đơn chỉ là phép toán (5)

# ✅ CÁCH KHỞI TẠO ĐÚNG: Bắt buộc phải có dấu phẩy ở sau!
b = (5,)
print(type(b)) # <class 'tuple'>
```

### ⚠️ Bẫy 2: Vừa duyệt vòng lặp `for` vừa xóa phần tử khỏi List
```python
# ❌ LỖI BỎ SÓT PHẦN TỬ LIÊN TIẾP:
so = [1, 2, 2, 3, 4]
for x in so:
    if x == 2:
        so.remove(x) # Con trỏ index bị dịch chuyển làm bỏ sót số 2 thứ hai!
print("Kết quả lỗi:", so) # In ra: [1, 2, 3, 4] -> Số 2 thứ hai vẫn còn nguyên!

# ✅ CÁCH SỬA 1: Duyệt trên một bản sao của mảng bằng cú pháp slice [:]
for x in so[:]:
    if x == 2:
        so.remove(x)

# ✅ CÁCH SỬA 2 (Khuyên dùng): Dùng List Comprehension
so_sach = [x for x in so if x != 2]
```

### ⚠️ Bẫy 3: Nhầm lẫn giữa `ds.sort()` và `sorted(ds)`
- `ds.sort()`: Sắp xếp danh sách gốc tại chỗ và **trả về `None`**! Nếu bạn gán `kq = ds.sort()` thì biến `kq` sẽ mang giá trị rỗng `None`.
- `sorted(ds)`: Giữ nguyên danh sách `ds`, tạo ra và trả về một danh sách mới toanh đã được sắp xếp.

### ⚠️ Bẫy 4: Tuple chứa List bên trong
Bản thân Tuple là bất biến (không thể đổi con trỏ sang đối tượng khác), nhưng nếu phần tử bên trong Tuple là một List (đối tượng Mutable), thì ruột của List đó **vẫn có thể bị thay đổi**!
```python
t = ([1, 2], "cố định")
t[0].append(3) # Hoàn toàn chạy được!
print(t)       # ([1, 2, 3], 'cố định')
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Xóa các phần tử trùng lặp nhưng vẫn giữ nguyên thứ tự xuất hiện
Cho danh sách: `ds = [10, 20, 10, 30, 20, 40, 10, 50]`.
Nếu bạn dùng `set(ds)`, các phần tử trùng lặp sẽ bị xóa nhưng thứ tự ban đầu sẽ bị xáo trộn. Hãy viết hàm `xoa_trung_giu_thu_tu(ds: list) -> list` để vừa xóa trùng vừa bảo toàn đúng thứ tự xuất hiện ban đầu (`[10, 20, 30, 40, 50]`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def xoa_trung_giu_thu_tu(ds: list) -> list:
    da_thay = set()
    ket_qua = []
    for x in ds:
        if x not in da_thay:
            da_thay.add(x)
            ket_qua.append(x)
    return ket_qua

# Cách 2 cực ngắn trong Python 3.7+ (dict giữ nguyên thứ tự chèn):
def xoa_trung_nhanh(ds: list) -> list:
    return list(dict.fromkeys(ds))

ds_test = [10, 20, 10, 30, 20, 40, 10, 50]
print(xoa_trung_giu_thu_tu(ds_test)) # [10, 20, 30, 40, 50]
print(xoa_trung_nhanh(ds_test))       # [10, 20, 30, 40, 50]
```
</details>

---

### 📝 Bài tập 2: Tách phần tử đầu, cuối và tính trung bình các phần tử giữa
Một ban giám khảo gồm 6 giám khảo chấm điểm một thí sinh: `diem = (8.5, 9.0, 7.5, 8.0, 9.5, 8.5)`.
Quy chế thi yêu cầu:
1. Sắp xếp điểm tăng dần.
2. Bỏ điểm thấp nhất và điểm cao nhất (dùng Unpacking `*`).
3. Tính điểm trung bình của các điểm còn lại ở giữa.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
diem_giam_khao = (8.5, 9.0, 7.5, 8.0, 9.5, 8.5)

# Bước 1: Sắp xếp điểm tăng dần
diem_sap_xep = sorted(diem_giam_khao)

# Bước 2: Dùng Extended Unpacking để bỏ điểm thấp nhất và cao nhất
thap_nhat, *diem_giua, cao_nhat = diem_sap_xep

# Bước 3: Tính trung bình các điểm ở giữa
diem_tb = sum(diem_giua) / len(diem_giua)

print(f"Điểm bị loại (thấp nhất): {thap_nhat}")
print(f"Điểm bị loại (cao nhất) : {cao_nhat}")
print(f"Các điểm được tính      : {diem_giua}")
print(f"Điểm chung cuộc         : {diem_tb:.2f}")
```
</details>

---

### 📝 Bài tập 3: Đảo ngược từng từ trong một danh sách câu
Cho một danh sách các câu: `cau = ["học python", "antigravity pro", "lập trình vui"]`.
Hãy viết chương trình biến đổi danh sách thành: `["python học", "pro antigravity", "vui trình lập"]` (thứ tự các từ trong mỗi câu bị đảo ngược, nhưng thứ tự các câu trong danh sách vẫn giữ nguyên).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
ds_cau = ["học python", "antigravity pro", "lập trình vui"]

ket_qua = []
for c in ds_cau:
    cac_tu = c.split()       # Chém câu thành list từ: ['học', 'python']
    cac_tu_dao = cac_tu[::-1] # Đảo ngược thứ tự từ: ['python', 'học']
    cau_moi = " ".join(cac_tu_dao) # Ghép lại: "python học"
    ket_qua.append(cau_moi)

# Viết gộp bằng List Comprehension:
ket_qua_nhanh = [" ".join(c.split()[::-1]) for c in ds_cau]

print("Kết quả:", ket_qua_nhanh)
# Output: ['python học', 'pro antigravity', 'vui trình lập']
```
</details>

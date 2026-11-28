# 📘 BÀI 03: COMPREHENSIONS TOÀN DIỆN (LIST, DICT, SET VÀ GENERATOR EXPRESSION)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình đang đứng trước một **dây chuyền phân loại cam ở nông trường**:
> - Cách làm thủ công: Bạn lấy một chiếc sọt rỗng (`dia = []`), cúi xuống nhặt từng quả cam trong thùng to (`for qua in thung:`), ngắm nghía xem quả có chín không (`if qua.chin:`), rồi dùng dao gọt vỏ và thả vào sọt (`dia.append(qua.got_vo())`). Viết mất 5-6 dòng code!
> - Cách làm với **Comprehension**: Bạn lắp một chiếc **băng chuyền cảm biến tự động**. Trái cây chạy qua băng chuyền, quả nào đạt chuẩn lập tức được robot gọt vỏ và bắn thẳng vào sọt mới chỉ trong **đúng 1 dòng code duy nhất**! Vừa ngắn gọn, vừa thanh lịch, lại vừa chạy nhanh hơn vòng lặp thường vì được tối ưu ở tầng ngôn ngữ C!

---

## 1. Khái Niệm Là Gì & Tại Sao Comprehension Được Yêu Thích?

Comprehension là cú pháp đặc sản của Python cho phép bạn tạo ra một bộ sưu tập mới từ một bộ sưu tập cũ bằng cách kết hợp: **Duyệt (`for`) + Biến đổi (`map`) + Lọc điều kiện (`filter`)** trên một dòng duy nhất.

Lợi ích:
1. **Ngắn gọn & Dễ đọc**: Giảm từ 5 dòng lệnh lồng nhau xuống còn 1 dòng trong sáng.
2. **Tốc độ thực thi nhanh hơn**: Vòng lặp Comprehension chạy trực tiếp bằng bytecode C bên dưới của Python, không phải liên tục gọi hàm `list.append()`.
3. **Đa dạng cấu trúc**: Python hỗ trợ cả 4 biến thể:
   - **List Comprehension**: Tạo danh sách `[...]`
   - **Set Comprehension**: Tạo tập hợp khử trùng `{...}`
   - **Dict Comprehension**: Tạo từ điển `{k: v ...}`
   - **Generator Expression**: Tạo máy phát lười biếng `(...)` tiết kiệm RAM tối đa.

---

## 2. Bảng Công Thức Thần Thánh Của Comprehensions

### 2.1. Phân biệt vị trí của `if` (Bẫy lớn nhất của người mới học!):
```text
Trường hợp 1: CHỈ CÓ IF (Lọc dữ liệu - Filter) ➔ ĐẶT Ở CUỐI CÙNG BÊN PHẢI:
[ <biểu_thức>  for <biến> in <danh_sách>  if <điều_kiện> ]

Trường hợp 2: CÓ CẢ IF VÀ ELSE (Toán tử 3 ngôi - Ternary) ➔ ĐẶT Ở ĐẦU TIÊN BÊN TRÁI:
[ <kết_quả_nếu_đúng> if <điều_kiện> else <kết_quả_nếu_sai>  for <biến> in <danh_sách> ]
```

### 2.2. Bảng 4 loại Comprehension:
| Loại Comprehension | Cú pháp mẫu | Kết quả trả về | Mục đích sử dụng |
| :--- | :--- | :--- | :--- |
| **List Comprehension** | `[x**2 for x in ds if x > 0]` | Danh sách `list` | Cần dữ liệu sẵn sàng trong RAM để index `[i]` |
| **Set Comprehension** | `{x % 3 for x in ds}` | Tập hợp `set` | Lọc trùng lặp tự động trong quá trình biến đổi |
| **Dict Comprehension** | `{ten: len(ten) for ten in ds}` | Từ điển `dict` | Tạo bảng ánh xạ khóa-giá trị tự động |
| **Generator Expression** | `(x**2 for x in ds)` | Trình tạo `generator` | **Dữ liệu lớn hàng triệu phần tử** (Chỉ tốn ~200 bytes RAM) |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm tại `03_comprehensions_list_dict_set.py`.

### 3.1. Làm phẳng ma trận 2 chiều (Nested List Comprehension)
Giả sử bạn có ma trận bảng tính 3x3 và muốn duỗi thẳng nó thành 1 mảng duy nhất:
```python
ma_tran = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Quy tắc đọc: Đọc theo thứ tự vòng lặp for từ trái sang phải
# "Với mỗi 'hang' trong 'ma_tran', với mỗi 'o' trong 'hang', lấy giá trị 'o'"
phang = [o for hang in ma_tran for o in hang]
print("Mảng phẳng 1D:", phang)
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

# ✨ MỚI TRÊN PYTHON 3.15 (PEP 798 - Unpacking in Comprehensions):
# Dùng trực tiếp dấu * hoặc ** bên trong Comprehension để làm phẳng / gộp siêu gọn!
phang_315 = [*hang for hang in ma_tran]
print("Mảng phẳng 1D (PEP 798):", phang_315)
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Gộp nhiều dict bằng ** trong Dict Comprehension (PEP 798):
cac_dict = [{"a": 1}, {"b": 2}, {"c": 3}]
gop_dict = {**d for d in cac_dict}
print("Gộp dict (PEP 798):", gop_dict)
# Output: {'a': 1, 'b': 2, 'c': 3}
```

### 3.2. So sánh bộ nhớ: List Comp vs Generator Expression
```python
import sys

n = 1_000_000 # 1 triệu số
list_comp = [x for x in range(n)]
gen_expr = (x for x in range(n))

print(f"List Comp tiêu tốn : {sys.getsizeof(list_comp):>10,} bytes RAM")
print(f"Generator tiêu tốn : {sys.getsizeof(gen_expr):>10,} bytes RAM")
# Kết quả:
# List Comp tiêu tốn :  8,448,728 bytes RAM (Chiếm ~8.5 MB ngay lập tức!)
# Generator tiêu tốn :        216 bytes RAM (Chỉ tốn 216 bytes!)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Đặt nhầm `if...else` ra đằng sau
```python
# ❌ LỖI CÚ PHÁP:
[x for x in range(5) if x % 2 == 0 else -1] # SyntaxError: invalid syntax

# ✅ CÁCH SỬA ĐÚNG: Khi có else, bắt buộc chuyển toàn bộ cụm if-else lên phía trước:
[x if x % 2 == 0 else -1 for x in range(5)] # [0, -1, 2, -1, 4]
```

### ⚠️ Bẫy 2: Lạm dụng Comprehension quá phức tạp (Mất tính dễ đọc)
Nhiều bạn cố tình viết 3 vòng `for` lồng nhau và 4 điều kiện `if` trên cùng một dòng để "khoe trình độ". Hậu quả là 1 tuần sau quay lại đọc không ai hiểu dòng code đó làm gì!
- **Quy tắc vàng**: Nếu biểu thức Comprehension vượt quá 2 vòng `for` hoặc phải xuống dòng nhiều lần, **hãy quay lại viết vòng lặp `for` truyền thống**! Triết lý của Python luôn đặt sự rõ ràng lên trên sự ngắn gọn.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Lọc và làm sạch danh sách email
Cho danh sách email người dùng đăng ký bị lỗi gõ phím:
`emails = ["  an@gmail.com ", "BINH@YAHOO.COM", "invalid-email", "chi@outlook.com  "]`
Hãy dùng List Comprehension để:
1. Cắt bỏ khoảng trắng thừa ở 2 đầu (`strip()`).
2. Chuyển toàn bộ về chữ thường (`lower()`).
3. Chỉ giữ lại những email có chứa ký tự `'@'`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
emails = ["  an@gmail.com ", "BINH@YAHOO.COM", "invalid-email", "chi@outlook.com  "]

# Viết trong 1 dòng Comprehension:
email_sach = [e.strip().lower() for e in emails if "@" in e]
print("Danh sách email sạch:", email_sach)
# Output: ['an@gmail.com', 'binh@yahoo.com', 'chi@outlook.com']
```
</details>

---

### 📝 Bài tập 2: Tạo từ điển đếm số lượng nguyên âm trong từng từ
Cho danh sách các từ: `cac_tu = ["python", "antigravity", "developer", "data"]`.
Hãy dùng Dict Comprehension để tạo một từ điển với Khóa là từ đó, Giá trị là **số lượng chữ cái nguyên âm** (`a, e, i, o, u`) có trong từ đó.
Ví dụ: `"python"` có 1 nguyên âm (`o`), `"developer"` có 4 nguyên âm (`e, e, o, e`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
cac_tu = ["python", "antigravity", "developer", "data"]
nguyen_am = set("aeiou")

# Kết hợp Dict Comp và hàm sum():
dem_nguyen_am = {
    tu: sum(1 for c in tu.lower() if c in nguyen_am)
    for tu in cac_tu
}

print("Kết quả:", dem_nguyen_am)
# Output: {'python': 1, 'antigravity': 4, 'developer': 4, 'data': 2}
```
</details>

---

### 📝 Bài tập 3: Chuyển vị ma trận (Transpose Matrix) bằng Comprehension
Cho một ma trận 2 x 3:
```python
ma_tran = [
    [1, 2, 3],
    [4, 5, 6]
]
```
Hãy dùng Nested List Comprehension để chuyển vị ma trận thành kích thước 3 x 2:
```python
[
    [1, 4],
    [2, 5],
    [3, 6]
]
```

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
ma_tran = [
    [1, 2, 3],
    [4, 5, 6]
]

# Số cột ban đầu là len(ma_tran[0]) = 3
# Lặp qua từng cột i, với mỗi cột lấy phần tử ở hàng hang[i]
ma_tran_chuyen_vi = [[hang[i] for hang in ma_tran] for i in range(len(ma_tran[0]))]

print("Ma trận chuyển vị:")
for h in ma_tran_chuyen_vi:
    print(" ", h)
# Output:
#   [1, 4]
#   [2, 5]
#   [3, 6]
```
</details>

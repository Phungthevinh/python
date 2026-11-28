# 📘 BÀI 01: BÀI TẬP THUẬT TOÁN KINH ĐIỂN CÓ HƯỚNG DẪN GIẢI TỪNG BƯỚC

---

## 🎯 1. Tại Sao Phải Luyện Tập Thuật Toán?

Thuật toán không phải là thứ gì đó cao siêu xa vời hay chỉ dành riêng cho các nhà toán học. Thuật toán đơn giản là **từng bước suy nghĩ logic để giải quyết một vấn đề trong đời sống một cách nhanh nhất và tốn ít công sức nhất**:
- **Ẩn dụ tra từ điển**: Bạn cần tìm một từ trong cuốn từ điển 1,000 trang. Bạn không lật từng trang từ trang 1 đến trang 1,000 (độ phức tạp tuyến tính O(n)), mà bạn mở ra ở giữa rồi phán đoán xem từ đó nằm ở nửa trước hay nửa sau (Tìm kiếm nhị phân O(log n)).
- **Ẩn dụ ghi sổ tay**: Khi tìm cặp đồ vật ăn khớp nhau trong một thùng đồ, thay vì cầm một món lên rồi bới tung cả thùng tìm món thứ hai, bạn vừa nhặt vừa ghi danh mục vào một cuốn sổ tay nhỏ (Bảng băm - Hash Map O(1)) để kiểm tra tức thì.

Dưới đây là 4 bài toán phỏng vấn kinh điển được giải thích cực kỳ dễ hiểu bằng phong cách Python hiện đại!

---

## 🛠️ 2. Bốn Bài Toán Kinh Điển & Hướng Dẫn Giải Chi Tiết

| Bài toán | Ý tưởng đời thực | Cấu trúc dữ liệu dùng | Độ phức tạp thời gian |
| :--- | :--- | :--- | :---: |
| **1. Two Sum** | Cuốn sổ tay ghi nhớ bù trừ | `dict` (Bảng băm) | O(n) |
| **2. Valid Parentheses** | Chồng đĩa (LIFO - Vào sau ra trước) | `list` (Ngăn xếp - Stack) | O(n) |
| **3. Merge Intervals** | Xếp lịch họp phòng chung | `sorted()` + duyệt tuyến tính | O(n log n) |
| **4. Top K Elements** | Bảng xếp hạng đếm lượt bình chọn | `collections.Counter` | O(n log k) (hoặc O(n log n) nếu lấy toàn bộ) |

---

### 🧩 Bài Toán 1: Two Sum (Tìm 2 Số Có Tổng Bằng Mục Tiêu)
- **Đề bài**: Cho một danh sách số nguyên `[2, 7, 11, 15]` và số mục tiêu `target = 9`. Hãy tìm chỉ số (index) của hai số có tổng cộng lại bằng đúng 9.
- **Ý tưởng đời thực**: 
  - Bạn cầm số `2` lên: Bạn nghĩ ngay *"Tôi cần tìm thêm số 7 nữa (9 - 2 = 7)"*. Bạn ghi nhớ số 2 và vị trí của nó vào sổ tay (`so_tay = {2: 0}`).
  - Đến số `7`: Bạn kiểm tra sổ tay thấy số `2` đã ghi sẵn ở vị trí 0! Lập tức trả về kết quả `(0, 1)`.

```python
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    da_duyet: dict[int, int] = {}
    for i, num in enumerate(nums):
        so_can_tim = target - num
        if so_can_tim in da_duyet:
            return (da_duyet[so_can_tim], i)
        da_duyet[num] = i
    return None
```

---

### 🧩 Bài Toán 2: Kiểm Tra Dãy Ngoặc Hợp Lệ (Valid Parentheses)
- **Đề bài**: Kiểm tra chuỗi chứa các dấu ngoặc `()`, `[]`, `{}` xem có đóng mở đúng thứ tự hay không:
  - `"{[()]}"` -> **Hợp lệ (True)**
  - `"{[(])}"` -> **Không hợp lệ (False)** (vì ngoặc tròn mở sau nhưng ngoặc vuông lại đóng chen ngang)
- **Ý tưởng đời thực**:
  - Tưởng tượng **chồng đĩa (Ngăn xếp - Stack)**:
    - Khi gặp ngoặc mở `(`, `[`, `{`: Đặt đĩa lên đỉnh chồng.
    - Khi gặp ngoặc đóng `)`, `]`, `}`: Nhấc chiếc đĩa trên đỉnh xuống xem có khớp loại không. Nếu rỗng hoặc không khớp -> Sai ngay lập tức!
    - Đến cuối cùng, nếu chồng đĩa trống rỗng -> Đúng chuẩn 100%!

```python
def kiem_tra_ngoac_hop_le(s: str) -> bool:
    bang_ngoac = {")": "(", "}": "{", "]": "["}
    stack: list[str] = []

    for char in s:
        if char in bang_ngoac.values():
            stack.append(char)
        elif char in bang_ngoac:
            if not stack or stack.pop() != bang_ngoac[char]:
                return False
        else:
            continue
    return len(stack) == 0
```

---

### 🧩 Bài Toán 3: Hợp Nhất Các Khoảng Trùng Lặp (Merge Intervals)
- **Đề bài**: Cho danh sách các khoảng thời gian họp `[(1, 3), (2, 6), (8, 10), (15, 18)]`. Hãy gộp những khung giờ bị lấn sang nhau thành một khung giờ duy nhất.
- **Ý tưởng đời thực**:
  - Cuộc họp thứ nhất: 1h - 3h.
  - Cuộc họp thứ hai: 2h - 6h (đã bắt đầu trước khi cuộc họp thứ nhất tan). Ta gộp lại thành 1h - 6h.
  - Cuộc họp 8h - 10h không liên quan, giữ nguyên. Kết quả là `[(1, 6), (8, 10), (15, 18)]`.

```python
def hop_nhat_khoang(khoang: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not khoang:
        return []
    sorted_khoang = sorted(khoang, key=lambda k: k[0])
    ket_qua: list[tuple[int, int]] = [sorted_khoang[0]]

    for dau, cuoi in sorted_khoang[1:]:
        truoc_dau, truoc_cuoi = ket_qua[-1]
        if dau <= truoc_cuoi:
            ket_qua[-1] = (truoc_dau, max(truoc_cuoi, cuoi))
        else:
            ket_qua.append((dau, cuoi))
    return ket_qua
```

---

### 🧩 Bài Toán 4: Tìm Top K Phần Tử Xuất Hiện Nhiều Nhất
- **Đề bài**: Cho danh sách từ khóa tìm kiếm, hãy tìm K từ khóa hot nhất (xuất hiện nhiều lần nhất).
- **Ý tưởng đời thực**: Đếm số phiếu bầu bằng máy đếm phiếu tự động `collections.Counter` và lấy ra K người có phiếu cao nhất.

```python
from collections import Counter

def top_k_phan_tu(danh_sach: list[str], k: int) -> list[tuple[str, int]]:
    return Counter(danh_sach).most_common(k)
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Chạy trực tiếp file code đính kèm:
```bash
python 09_Thuc_Hanh_Va_Du_An_Mau/01_bai_tap_thuat_toan_co_ban_kem_loi_giai.py
```

### Kết quả hiển thị:
```text
======================================================================
📘 BÀI 09_01: BÀI TẬP THUẬT TOÁN KINH ĐIỂN VỚI PYTHON HIỆN ĐẠI
======================================================================

--- 1. BÀI TOÁN TWO SUM ---
--- INPUT ---: nums = [2, 7, 11, 15], target = 9
--- OUTPUT ---: Chỉ số hai số cộng lại bằng 9 là: (0, 1)

--- 2. BÀI TOÁN KIỂM TRA DÃY NGOẶC HỢP LỆ ---
--- INPUT ---: Chuỗi 1 = '{[()()]}' | Chuỗi 2 = '{[(])}'
--- OUTPUT ---:
  * Chuỗi 1 hợp lệ: True
  * Chuỗi 2 hợp lệ: False

--- 3. BÀI TOÁN HỢP NHẤT CÁC KHOẢNG (MERGE INTERVALS) ---
--- INPUT ---: [(1, 3), (2, 6), (8, 10), (15, 18)]
--- OUTPUT ---: [(1, 6), (8, 10), (15, 18)]

--- 4. BÀI TOÁN TOP K TỪ KHÓA PHỔ BIẾN ---
--- INPUT ---: ['ai', 'python', 'data', 'python', 'ai', 'cloud', 'python', 'ai', 'ai'] (Lấy Top 2)
--- OUTPUT ---: [('ai', 4), ('python', 3)]

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Dùng 2 vòng `for` lồng nhau khiến thuật toán chạy chậm rùa bò
```python
# ❌ CÁCH LÀM NGÂY THƠ - O(n^2):
# Nếu danh sách có 1,000,000 phần tử, máy tính phải thực hiện 1,000,000,000,000 phép so sánh!
def two_sum_slow(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)

# ✅ CÁCH TỐI ƯU BẰNG DICT - O(n):
# Chỉ duyệt qua 1 lần duy nhất, tra cứu sổ tay trong O(1)!
```

### ⚠️ Bẫy 2: Sửa đổi danh sách khi đang lặp duyệt qua chính nó
```python
# ❌ LỖI KINH ĐIỂN: Xóa phần tử chẵn trong khi duyệt
numbers = [1, 2, 2, 3, 4]
for num in numbers:
    if num % 2 == 0:
        numbers.remove(num)
# Kết quả bất ngờ: numbers vẫn còn [1, 2, 3] vì chỉ số bị dịch chuyển lệch!

# ✅ CÁCH SỬA ĐÚNG: Dùng List Comprehension tạo danh sách mới
numbers = [num for num in numbers if num % 2 != 0]
```

### ⚠️ Bẫy 3: Quên kiểm tra trường hợp biên (Edge Cases)
Người mới thường quên kiểm tra mảng rỗng `[]`, mảng chỉ có 1 phần tử hoặc chuỗi toàn dấu mở ngoặc `"(((("`. Luôn nhớ kiểm tra điều kiện kết thúc như `if not nums: return []`.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Tìm phần tử trùng lặp đầu tiên trong danh sách (First Duplicate)
Cho danh sách số nguyên `[2, 1, 3, 5, 3, 2]`. Hãy tìm số đầu tiên xuất hiện lần thứ hai (ở đây là số 3, vì số 3 lặp lại ở vị trí thứ 4, trước khi số 2 lặp lại ở vị trí thứ 5). Nếu không có số nào trùng, trả về `-1`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
def tim_phan_tu_trung_dau_tien(nums: list[int]) -> int:
    da_thay = set()
    for num in nums:
        if num in da_thay:
            return num
        da_thay.add(num)
    return -1

# Chạy thử:
ds = [2, 1, 3, 5, 3, 2]
print(f"Số trùng đầu tiên: {tim_phan_tu_trung_dau_tien(ds)}")  # In ra: 3
```
*Giải thích*: Dùng `set` để tra cứu trong O(1). Ngay khi gặp số đã có trong `set`, đó chính là số đầu tiên bị lặp lại!
</details>

---

### 📌 Bài tập 2: Gom nhóm các từ đảo chữ (Group Anagrams)
Cho danh sách các từ: `["eat", "tea", "tan", "ate", "nat", "bat"]`. Hãy gom nhóm các từ có cùng các chữ cái lại với nhau thành danh sách các nhóm.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
from collections import defaultdict

def gom_nhom_dao_chu(words: list[str]) -> list[list[str]]:
    nhom: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        # Sắp xếp các ký tự làm khóa chuẩn: "eat" -> "aet", "tea" -> "aet"
        khoa = "".join(sorted(word))
        nhom[khoa].append(word)
    return list(nhom.values())

# Chạy thử:
tu = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(gom_nhom_dao_chu(tu))
# Kết quả: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```
*Giải thích*: Các từ đảo chữ khi sắp xếp lại các ký tự theo bảng chữ cái thì đều cho ra cùng một chuỗi khóa đại diện. Dùng `defaultdict(list)` để gom nhóm cực kỳ gọn gàng.
</details>

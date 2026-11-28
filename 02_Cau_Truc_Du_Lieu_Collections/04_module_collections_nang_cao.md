# 📘 BÀI 04: CÁC CẤU TRÚC DỮ LIỆU NÂNG CAO TRONG MODULE COLLECTIONS

> **Góc nhìn người học**: Dù `list`, `dict`, `set` của Python đã rất tuyệt vời, nhưng trong thực tế phát triển phần mềm, bạn sẽ liên tục gặp những bài toán khiến bạn phải viết đi viết lại hàng đống code phụ trợ nhàm chán:
> - Bạn muốn đếm tần suất 1000 từ xuất hiện trong bài báo? Nếu dùng dict thường, bạn phải viết vòng lặp kiểm tra `if tu not in d: d[tu] = 0; d[tu] += 1`.
> - Bạn muốn gom nhóm các sinh viên theo tỉnh thành? Bạn phải liên tục viết `d.setdefault(tinh, []).append(sv)`.
> - Bạn cần một cấu trúc lưu dữ liệu nhẹ như Tuple nhưng lại muốn gọi `p.x, p.y` thay vì nhớ chỉ số `p[0], p[1]` mù mờ?
> 
> Thay vì tự phát minh lại bánh xe, thư viện chuẩn **`collections`** (đi kèm sẵn trong Python) mang đến cho bạn **5 vũ khí tối thượng chuyên biệt** để giải quyết các bài toán trên chỉ trong 1 dòng code!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Module `collections`?

Module `collections` cung cấp các kiểu dữ liệu container thay thế nâng cao cho các kiểu dữ liệu dựng sẵn của Python:
1. **`Counter`**: Máy đếm tự động siêu tốc, hỗ trợ cộng trừ tần suất và tìm Top N phần tử phổ biến nhất.
2. **`defaultdict`**: Từ điển có nhà máy sản xuất giá trị mặc định, vĩnh viễn không bao giờ phát sinh lỗi `KeyError`.
3. **`deque` (Double-ended queue)**: Hàng đợi hai đầu siêu tốc O(1), vượt trội hoàn toàn so với List khi cần thêm/xóa phần tử ở đầu mảng.
4. **`namedtuple`**: Tạo ra các lớp dữ liệu bất biến siêu nhẹ, vừa đọc được bằng tên thuộc tính vừa đọc được bằng chỉ số index, tiết kiệm bộ nhớ gấp nhiều lần so với Class thông thường.
5. **`ChainMap`**: Xếp chồng nhiều từ điển lên nhau để tra cứu cấu hình theo thứ tự ưu tiên (CLI > File > Mặc định).

---

## 2. Bảng Tóm Tắt 5 Cấu Trúc Nòng Cốt Của Module `collections`

| Tên cấu trúc | Ẩn dụ đời thực | Đặc tính nổi bật nhất | Ví dụ cú pháp |
| :--- | :--- | :--- | :--- |
| **`Counter`** | Chiếc máy đếm tiền trong ngân hàng | Đếm tần suất, hỗ trợ `c.most_common(n)`, phép toán `+`, `-`, `&`, `\|` | `Counter(["táo", "cam", "táo"])` |
| **`defaultdict`** | Quầy lễ tân tự động điền đơn hộ khách | Tự động gọi `factory_function` khi gặp khóa chưa từng có | `defaultdict(list)`, `defaultdict(int)` |
| **`deque`** | Ống nghiệm mở 2 đầu | Thêm và rút ở **cả 2 đầu** đạt tốc độ O(1), hỗ trợ xoay vòng `rotate` | `deque(maxlen=5)` |
| **`namedtuple`** | Chiếc thẻ căn cước có in rõ tên từng ô | Tuple có tên trường, bất biến, hỗ trợ `_asdict()`, `_replace()` | `Point = namedtuple("Point", ["x", "y"])` |
| **`ChainMap`** | Xếp chồng các tấm kính trong suốt | Tìm kiếm khóa xuyên qua nhiều từ điển theo thứ tự ưu tiên | `ChainMap(cli, env, default)` |

> [!TIP]
> **Mở rộng hiện đại:**
> - Nếu dự án dùng Type Hints đầy đủ, hãy ưu tiên `typing.NamedTuple` (`class Point(NamedTuple): x: int; y: int`) thay cho `collections.namedtuple`.
> - Module `collections` còn có `OrderedDict` (dù `dict` thường đã giữ thứ tự chèn từ Python 3.7+, `OrderedDict` vẫn hữu ích khi cần `move_to_end()` làm LRU Cache hoặc so sánh `==` có xét thứ tự khóa).

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `04_module_collections_nang_cao.py`.

### 3.1. Đếm từ và tìm Top sản phẩm bán chạy với `Counter`
```python
from collections import Counter

don_hang = ["Áo thun", "Quần jean", "Áo thun", "Giày", "Áo thun", "Quần jean"]
dem = Counter(don_hang)

print("Tần suất bán:", dem)
# Output: Counter({'Áo thun': 3, 'Quần jean': 2, 'Giày': 1})

# Lấy 2 sản phẩm bán chạy nhất:
top_2 = dem.most_common(2)
print("Top 2 bán chạy:", top_2)
# Output: [('Áo thun', 3), ('Quần jean', 2)]
```

### 3.2. Gom nhóm không sợ KeyError với `defaultdict`
```python
from collections import defaultdict

sinh_vien = [("CNTT", "An"), ("Kinh tế", "Bình"), ("CNTT", "Cường")]
khoa_dict = defaultdict(list)

for khoa, ten in sinh_vien:
    khoa_dict[khoa].append(ten) # Không cần if-else kiểm tra khóa!

print(dict(khoa_dict))
# Output: {'CNTT': ['An', 'Cường'], 'Kinh tế': ['Bình']}
```

### 3.3. Dùng `namedtuple` thay cho Class cồng kềnh
```python
from collections import namedtuple

# Định nghĩa cấu trúc HọcSinh gồm 3 trường: ten, tuoi, diem
HocSinh = namedtuple("HocSinh", ["ten", "tuoi", "diem"])

hs1 = HocSinh(ten="Nguyễn Văn An", tuoi=18, diem=9.5)
print("Tên:", hs1.ten)       # Truy cập theo tên như Class: 'Nguyễn Văn An'
print("Điểm:", hs1[2])       # Truy cập theo chỉ số như Tuple: 9.5

# Tạo bản sao cập nhật điểm bằng _replace():
hs1_moi = hs1._replace(diem=10.0)
print("Sau khi nâng điểm:", hs1_moi)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: `defaultdict` tự động sinh khóa ngay cả khi bạn CHỈ ĐỌC
```python
from collections import defaultdict
d = defaultdict(int)
d["a"] = 10

# Bạn chỉ muốn xem xem khóa "b" có giá trị gì:
val = d["b"] # Trả về 0 (giá trị mặc định)
# NHƯNG VÔ TÌNH ĐÃ THÊM LUÔN KHÓA "b" VÀO DICT!
print(d) # defaultdict(<class 'int'>, {'a': 10, 'b': 0})
```
- **Khắc phục**: Nếu chỉ muốn kiểm tra xem khóa có tồn tại hay không mà không muốn làm biến dạng dict, hãy dùng toán tử `in`: `if "b" in d: ...`.

### ⚠️ Bẫy 2: Cố tình gán lại giá trị cho `namedtuple`
`namedtuple` bản chất là Tuple nên nó **bất biến (Immutable)**!
```python
hs = HocSinh("An", 18, 9.0)
# hs.diem = 10.0  ❌ LỖI NGAY: AttributeError: can't set attribute

# ✅ CÁCH ĐÚNG: Dùng phương thức _replace() để tạo ra đối tượng mới
hs_moi = hs._replace(diem=10.0)
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Cài đặt bộ đệm lịch sử lệnh (History Buffer) bằng `deque`
Tạo một bộ đệm lưu lịch sử 3 câu lệnh gần nhất người dùng gõ vào terminal. Sử dụng `deque(maxlen=3)`.
Khi người dùng gõ lần lượt: `"ls"`, `"cd data"`, `"python main.py"`, `"git status"`, hãy in ra lịch sử còn lưu trong bộ nhớ đệm.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
from collections import deque

# maxlen=3 đảm bảo bộ đệm không bao giờ vượt quá 3 phần tử
lich_su = deque(maxlen=3)

cac_lenh = ["ls", "cd data", "python main.py", "git status"]
for cmd in cac_lenh:
    lich_su.append(cmd)
    print(f"Gõ '{cmd:<15}' -> Lịch sử hiện tại: {list(lich_su)}")

# Lệnh đầu tiên "ls" tự động bị đẩy ra khi thêm "git status"
print("Kết quả cuối cùng trong bộ đệm:", list(lich_su))
# Output: ['cd data', 'python main.py', 'git status']
```
</details>

---

### 📝 Bài tập 2: So khớp ký tự Anagram (Hai từ đảo chữ cái của nhau)
Hai từ được gọi là Anagram nếu chúng chứa cùng một tập hợp chữ cái với số lượng giống hệt nhau (ví dụ: `"listen"` và `"silent"`, hoặc `"triangle"` và `"integral"`).
Hãy viết hàm `kiem_tra_anagram(tu1: str, tu2: str) -> bool` chỉ bằng **đúng 1 dòng code sử dụng `Counter`**.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
from collections import Counter

def kiem_tra_anagram(tu1: str, tu2: str) -> bool:
    # Hai từ là anagram nếu và chỉ nếu bảng đếm ký tự của chúng bằng nhau!
    return Counter(tu1.lower().replace(" ", "")) == Counter(tu2.lower().replace(" ", ""))

print("listen vs silent     :", kiem_tra_anagram("listen", "silent"))       # True
print("hello vs world       :", kiem_tra_anagram("hello", "world"))         # False
print("triangle vs integral :", kiem_tra_anagram("triangle", "integral"))   # True
```
</details>

---

### 📝 Bài tập 3: Cấu hình hệ thống đa tầng với `ChainMap`
Giả sử một ứng dụng đọc cấu hình từ 3 nguồn:
1. `cli_args = {"port": 9090}` (Tham số dòng lệnh người dùng truyền vào).
2. `env_vars = {"port": 8080, "db_host": "db.prod.internal"}` (Biến môi trường hệ thống).
3. `defaults = {"port": 8000, "db_host": "localhost", "timeout": 30}` (Cấu hình mặc định trong code).

Hãy dùng `ChainMap` để tìm giá trị của `port`, `db_host` và `timeout` theo thứ tự ưu tiên: CLI > Env > Defaults.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
from collections import ChainMap

cli_args = {"port": 9090}
env_vars = {"port": 8080, "db_host": "db.prod.internal"}
defaults = {"port": 8000, "db_host": "localhost", "timeout": 30}

# Sắp xếp ChainMap theo thứ tự ưu tiên từ trái sang phải
cau_hinh = ChainMap(cli_args, env_vars, defaults)

print("Cấu hình được kích hoạt:")
print("  * port    :", cau_hinh["port"])     # 9090 (Lấy từ CLI)
print("  * db_host :", cau_hinh["db_host"])  # db.prod.internal (Lấy từ Env)
print("  * timeout :", cau_hinh["timeout"])  # 30 (Lấy từ Defaults)
```
</details>

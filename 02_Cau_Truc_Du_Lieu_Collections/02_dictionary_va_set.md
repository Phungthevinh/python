# 📘 BÀI 02: TỪ ĐIỂN (DICTIONARY), BẢNG BĂM (HASH TABLE) VÀ ĐẠI SỐ TẬP HỢP (SET)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình đang quản lý một **kho hành lý ở sân bay với 100,000 chiếc vali**:
> - Nếu bạn xếp các vali thành một hàng dài (kiểu `list`), mỗi khi khách đến lấy đồ, bạn phải chạy từ chiếc vali số 1 đến chiếc vali số 100,000 để đọc tên từng người (Độ phức tạp O(n) - Khách sẽ phải chờ cả tiếng đồng hồ!).
> - Nhưng nếu bạn dùng **Bảng băm (Hash Table) của Dictionary / Set**: Mỗi khách gửi đồ được phát một chiếc vé có mã vạch (Khóa - Key). Khi khách đưa vé, máy quét băm mã vạch đó ra **chính xác tọa độ kệ để đồ số #8492**. Bạn bước đúng 1 bước tới đó và nhấc chiếc vali ra ngay lập tức (Độ phức tạp O(1) - **Chỉ mất 0.000001 giây** dù kho có 10 triệu chiếc vali)!

---

## 1. Khái Niệm Là Gì & Nguyên Lý Bảng Băm (Hash Table)?

Dictionary (`dict`) và Set (`set`) là hai cấu trúc dữ liệu mạnh mẽ và phổ biến nhất trong Python:
1. **Dictionary (`{key: value}`)**: Lưu trữ các cặp **Khóa - Giá trị**. Bạn tra cứu dữ liệu thông qua Khóa chứ không qua chỉ số index `0, 1, 2`.
2. **Set (`{x, y, z}`)**: Tập hợp các phần tử **độc nhất, không trùng lặp**. Bất kỳ phần tử nào trùng nhau khi đưa vào Set đều tự động bị gộp thành một.
3. **Tại sao Khóa bắt buộc phải Hashable (Bất biến)?**
   - Để tìm kiếm với tốc độ O(1), Python dùng hàm `hash(key)` để tính ra địa chỉ ô nhớ. Nếu giá trị của khóa bị thay đổi sau khi tạo, mã băm sẽ bị lệch và Python sẽ không bao giờ tìm lại được món đồ đó nữa!
   - Do đó: `int`, `float`, `str`, `tuple`, `frozenset`, `frozendict` *(mới trên Python 3.15)* là **Bất biến ➔ Làm Khóa được**.
   - `list`, `dict`, `set` là **Khả biến (Mutable) ➔ KHÔNG THỂ làm Khóa** (ném lỗi `TypeError: unhashable type`).

---

## 2. Bảng Cú Pháp & Các Phương Thức Cốt Lõi

### Bảng phương thức chuẩn của Dictionary:
| Phương thức / Cú pháp | Ý nghĩa hoạt động | Độ phức tạp | Ví dụ code |
| :--- | :--- | :--- | :--- |
| `d[key]` | Đọc giá trị theo khóa (ném `KeyError` nếu không có) | O(1) | `d["ten"]` |
| `d[key] = value` | **Thêm mới** nếu `key` chưa có, hoặc **cập nhật (ghi đè)** nếu `key` đã có | O(1) | `d["tuoi"] = 21` |
| `d.get(key, default)` | Đọc an toàn: trả về `default` nếu không có khóa | O(1) | `d.get("tuoi", 18)` |
| `d.setdefault(key, default)` | **Chỉ thêm nếu chưa có** khóa (không ghi đè giá trị cũ), trả về giá trị | O(1) | `d.setdefault("diem", 0)` |
| `d.keys()`, `d.values()` | Lấy danh sách toàn bộ khóa / toàn bộ giá trị | O(1) view | `list(d.keys())` |
| `d.items()` | Lấy cặp `(key, value)` để duyệt vòng lặp `for` | O(1) view | `for k, v in d.items():` |
| `d.pop(key, default)` | Rút và xóa cặp khóa-giá trị ra khỏi từ điển | O(1) | `val = d.pop("lop")` |
| `d.popitem()` | Xóa và trả về cặp `(key, value)` chèn cuối cùng (LIFO) | O(1) | `k, v = d.popitem()` |
| `d.update(other)` | **Thêm / cập nhật hàng loạt tại chỗ (in-place)** từ dict khác, cặp `(k, v)` hoặc kwargs; trả về `None` | O(k) | `d.update({"a": 1}, b=2)` |
| `d \|= other` (PEP 584) | Toán tử **cập nhật tại chỗ (in-place)** giống `update()` (bên phải ghi đè bên trái) | O(k) | `d \|= {"tuoi": 22}` |
| `d1 \| d2` (PEP 584) | Toán tử hợp nhất **tạo từ điển mới** (không sửa `d1`, `d2`; bên phải ghi đè bên trái) | O(n) | `d_moi = d1 \| d2` |
| `frozendict(d)` *(PEP 814 - Python 3.15)* | Từ điển **bất biến**, hashable (làm khóa Dict / phần tử Set được) | O(n) | `cfg = frozendict({"port": 8080})` |

### Bảng so sánh 5 cách Thêm và Cập nhật (Update) phần tử trong Dictionary:
| Cách dùng | Thêm khóa mới? | Ghi đè khóa cũ? | Sửa trực tiếp `d` (in-place)? | Khi nào nên dùng? |
| :--- | :---: | :---: | :---: | :--- |
| `d[key] = val` | ✅ Có | ✅ Có | ✅ Có | Thêm hoặc sửa **1 cặp** khóa–giá trị nhanh gọn nhất |
| `d.setdefault(key, val)` | ✅ Có | ❌ **Không** | ✅ Có | Khởi tạo giá trị mặc định mà **không làm mất** dữ liệu đã có |
| `d.update(other)` | ✅ Có | ✅ Có | ✅ Có (trả `None`) | Thêm/cập nhật **nhiều khóa cùng lúc** (hỗ trợ dict, list tuple, `key=val`) |
| `d \|= other` | ✅ Có | ✅ Có | ✅ Có | Giống `update()` nhưng cú pháp ngắn gọn hiện đại (Python 3.9+) |
| `d_moi = d1 \| d2` | ✅ Có | ✅ Có | ❌ **Tạo dict mới** | Hợp nhất 2 dict mà muốn **giữ nguyên bản gốc** `d1`, `d2` |

### Bảng đại số tập hợp của Set:
| Toán tử toán học | Phương thức tương đương | Ý nghĩa toán học | Minh họa |
| :---: | :---: | :--- | :--- |
| `A & B` | `A.intersection(B)` | **Phép Giao**: Các phần tử **cả hai bên đều có** | Kỹ năng chung |
| `A \| B` | `A.union(B)` | **Phép Hội**: Tổng hợp tất cả phần tử (khử trùng lặp) | Toàn bộ kỹ năng |
| `A - B` | `A.difference(B)` | **Phép Hiệu**: Phần tử **chỉ có ở A mà B không có** | Kỹ năng riêng của A |
| `A ^ B` | `A.symmetric_difference(B)` | **Hiệu đối xứng**: Phần tử chỉ thuộc về 1 trong 2 bên | Bỏ phần chung |
| `s.add(x)` | N/A | Thêm 1 phần tử vào tập hợp | `s.add("Python")` |
| `s.discard(x)` | N/A | Xóa `x` an toàn (không báo lỗi nếu `x` không có) | ✅ Khuyên dùng |
| `s.remove(x)` | N/A | Xóa `x` (ném lỗi `KeyError` nếu không tìm thấy `x`) | ⚠️ Dễ văng lỗi |
| `frozenset(iterable)` | N/A | Tập hợp đóng băng **bất biến**, có thể làm khóa Dict | `frozenset([1, 2])` |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `02_dictionary_va_set.py`.

### 3.1. Thêm mới và Cập nhật (Update) phần tử trong Dictionary
```python
sinh_vien = {"ten": "An", "tuoi": 20}

# 1. Thêm khóa mới & Cập nhật khóa cũ bằng toán tử gán d[key] = value
sinh_vien["email"] = "an@example.com"  # Chưa có 'email' -> THÊM MỚI
sinh_vien["tuoi"] = 21                 # Đã có 'tuoi'    -> GHI ĐÈ (20 -> 21)

# 2. Chỉ thêm nếu chưa tồn tại bằng setdefault() (KHÔNG ghi đè khóa đã có)
sinh_vien.setdefault("ten", "Bình")    # 'ten' đã có -> giữ nguyên "An"
sinh_vien.setdefault("diem", 8.5)      # 'diem' chưa có -> thêm 8.5

# 3. Cập nhật hàng loạt tại chỗ (in-place) bằng .update()
# Nhận được: dict khác, từ khóa (kwargs), hoặc danh sách các cặp (key, value)
sinh_vien.update({"lop": "12A", "diem": 9.0})        # Truyền bằng dict
sinh_vien.update(que_quan="Hà Nội", tuoi=22)         # Truyền bằng keyword arguments
sinh_vien.update([("xep_loai", "Giỏi")])             # Truyền bằng list các tuple (k, v)

# 4. Cập nhật tại chỗ gọn gàng bằng toán tử |= (PEP 584)
sinh_vien |= {"hoc_bong": True, "diem": 9.5}

print("Hồ sơ sau khi thêm & cập nhật:", sinh_vien)
# Output:
# Hồ sơ sau khi thêm & cập nhật: {'ten': 'An', 'tuoi': 22, 'email': 'an@example.com',
# 'diem': 9.5, 'lop': '12A', 'que_quan': 'Hà Nội', 'xep_loai': 'Giỏi', 'hoc_bong': True}
```

### 3.2. Hợp nhất tạo Dictionary mới bằng toán tử `|` (PEP 584)
```python
cau_hinh_mac_dinh = {"theme": "light", "font": 14, "auto_save": True}
cau_hinh_nguoi_dung = {"theme": "dark", "zoom": 120}

# Khác với update() và |=, toán tử | TẠO RA DICT MỚI và giữ nguyên 2 dict ban đầu.
# Bên phải (người dùng) sẽ ghi đè các giá trị trùng lặp của bên trái:
cau_hinh_tong_hop = cau_hinh_mac_dinh | cau_hinh_nguoi_dung
print("Cấu hình cuối cùng:", cau_hinh_tong_hop)
# Output: {'theme': 'dark', 'font': 14, 'auto_save': True, 'zoom': 120}
```

### 3.3. Lọc danh sách kỹ năng ứng viên bằng đại số tập hợp
```python
ky_nang_yeu_cau = {"Python", "SQL", "Docker", "Git"}
ky_nang_ung_vien = {"Python", "Java", "Git", "HTML"}

# 1. Những kỹ năng ứng viên đã đáp ứng (Giao &)
da_co = ky_nang_yeu_cau & ky_nang_ung_vien
print("Kỹ năng phù hợp:", da_co) # {'Python', 'Git'}

# 2. Những kỹ năng còn thiếu cần học thêm (Hiệu -)
con_thieu = ky_nang_yeu_cau - ky_nang_ung_vien
print("Kỹ năng cần bổ sung:", con_thieu) # {'SQL', 'Docker'}
```

### 3.4. Từ điển bất biến `frozendict` dựng sẵn (Python 3.15 - PEP 814)
```python
# frozendict là đối trọng bất biến của dict (tương tự frozenset với set)
cau_hinh_co_dinh = frozendict({"host": "localhost", "port": 8080})

# Vì hashable, frozendict có thể làm khóa cho dict cache hoặc đưa vào set:
bo_nho_dem = {cau_hinh_co_dinh: "Kết nối thành công"}
print("Tra cứu từ cache:", bo_nho_dem[cau_hinh_co_dinh])
# Output: Tra cứu từ cache: Kết nối thành công
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Khởi tạo tập hợp rỗng bằng `{}` bị nhầm sang Dictionary
```python
# ❌ LỖI RẤT PHỔ BIẾN:
tap_hop_rong = {}
print(type(tap_hop_rong)) # <class 'dict'> ! Đây là TỪ ĐIỂN rỗng, KHÔNG PHẢI SET!

# ✅ CÁCH KHỞI TẠO TẬP HỢP RỖNG ĐÚNG:
tap_hop_chuan = set()
print(type(tap_hop_chuan)) # <class 'set'>
```

### ⚠️ Bẫy 2: Sửa đổi số lượng phần tử của Dict khi đang duyệt vòng lặp
```python
d = {"a": 1, "b": 2, "c": 3}
# ❌ LỖI SẬP CHƯƠNG TRÌNH:
for k in d:
    if d[k] % 2 != 0:
        del d[k] # RuntimeError: dictionary changed size during iteration!

# ✅ CÁCH SỬA ĐÚNG: Lặp trên bản sao danh sách khóa bằng list(d.keys())
for k in list(d.keys()):
    if d[k] % 2 != 0:
        del d[k]
```

### ⚠️ Bẫy 3: Cố tình dùng List hoặc Set làm Khóa cho Dictionary
```python
# ❌ BẮN LỖI:
ds = [1, 2]
d = {ds: "dữ liệu"} # TypeError: unhashable type: 'list'

# ✅ CÁCH SỬA: Chuyển List thành Tuple (hoặc Set thành frozenset)
tp = tuple(ds)
d = {tp: "dữ liệu"} # Hợp lệ 100%!
```

### ⚠️ Bẫy 4: Gán kết quả của `d.update(...)` ngược lại vào biến `d`
```python
# ❌ LỖI KINH ĐIỂN: .update() sửa trực tiếp tại chỗ và LUÔN trả về None!
d = {"ten": "An"}
d = d.update({"tuoi": 20})
print(d) # None ! Toàn bộ dữ liệu từ điển đã bị mất!

# ✅ CÁCH SỬA ĐÚNG: Gọi trực tiếp không gán, hoặc dùng toán tử | nếu muốn tạo dict mới
d = {"ten": "An"}
d.update({"tuoi": 20})       # Sửa tại chỗ -> {'ten': 'An', 'tuoi': 20}
d_moi = d | {"lop": "12A"}   # Tạo bản mới -> {'ten': 'An', 'tuoi': 20, 'lop': '12A'}
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Đếm tần suất xuất hiện của từng từ trong câu
Cho một câu văn tiếng Việt: `"học lập trình python cùng antigravity lập trình rất vui và python rất mạnh"`.
Hãy dùng Dictionary để đếm xem mỗi từ xuất hiện bao nhiêu lần trong câu.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
cau = "học lập trình python cùng antigravity lập trình rất vui và python rất mạnh"
cac_tu = cau.split()

dem = {}
for tu in cac_tu:
    # Nếu từ chưa có thì gán 0, sau đó cộng thêm 1
    dem[tu] = dem.get(tu, 0) + 1

print("Bảng tần suất xuất hiện:")
for tu, so_lan in dem.items():
    print(f"  * {tu:<12}: {so_lan} lần")
```
</details>

---

### 📝 Bài tập 2: Tìm những người bạn chung giữa hai người dùng mạng xã hội
Cho danh sách bạn bè của An và Bình:
- Bạn của An: `ban_an = ["Minh", "Hoàng", "Dũng", "Lan", "Hương"]`
- Bạn của Bình: `ban_binh = ["Lan", "Tuấn", "Hương", "Trang", "Dũng"]`
Hãy dùng `set` để tìm:
1. Danh sách bạn chung của cả hai người.
2. Danh sách những người chỉ là bạn của An mà không phải bạn của Bình.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
ban_an = ["Minh", "Hoàng", "Dũng", "Lan", "Hương"]
ban_binh = ["Lan", "Tuấn", "Hương", "Trang", "Dũng"]

set_an = set(ban_an)
set_binh = set(ban_binh)

# 1. Bạn chung (Phép Giao &)
ban_chung = set_an & set_binh
print("Bạn chung của An và Bình :", list(ban_chung)) # ['Dũng', 'Lan', 'Hương']

# 2. Chỉ riêng bạn An (Phép Hiệu -)
chi_ban_an = set_an - set_binh
print("Chỉ là bạn của riêng An  :", list(chi_ban_an)) # ['Minh', 'Hoàng']
```
</details>

---

### 📝 Bài tập 3: Đảo ngược từ điển (Invert Dictionary)
Cho một từ điển ánh xạ `Mã số sinh viên -> Tên khoa`:
```python
sinh_vien_khoa = {
    "SV01": "Công nghệ thông tin",
    "SV02": "Kinh tế",
    "SV03": "Công nghệ thông tin",
    "SV04": "Ngoại ngữ",
    "SV05": "Kinh tế"
}
```
Hãy viết chương trình đảo ngược từ điển trên thành: `Tên khoa -> Danh sách các mã số sinh viên`:
`{"Công nghệ thông tin": ["SV01", "SV03"], "Kinh tế": ["SV02", "SV05"], "Ngoại ngữ": ["SV04"]}`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
sinh_vien_khoa = {
    "SV01": "Công nghệ thông tin",
    "SV02": "Kinh tế",
    "SV03": "Công nghệ thông tin",
    "SV04": "Ngoại ngữ",
    "SV05": "Kinh tế"
}

khoa_sinh_vien = {}
for sv, khoa in sinh_vien_khoa.items():
    # Dùng setdefault: Nếu chưa có khoa này thì tạo list rỗng [], rồi append mã SV vào
    khoa_sinh_vien.setdefault(khoa, []).append(sv)

print("Từ điển sau khi đảo ngược:")
for khoa, ds_sv in khoa_sinh_vien.items():
    print(f"  * {khoa:<25}: {ds_sv}")
```
</details>

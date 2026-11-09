# 📘 BÀI 02: TỪ ĐIỂN (DICTIONARY), BẢNG BĂM (HASH TABLE) VÀ ĐẠI SỐ TẬP HỢP (SET)

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ khám phá cấu trúc dữ liệu được coi là "trái tim và linh hồn" của Python:
1. **Nguyên lý Bảng băm (Hash Table):** Tại sao Dictionary và Set lại có tốc độ tìm kiếm siêu tốc $O(1)$ dù dữ liệu lên tới 10 triệu phần tử?
2. **Quy tắc của Khóa (Keys):** Thế nào là đối tượng có thể băm (Hashable)? Tại sao List không thể làm Khóa?
3. **Các kỹ thuật Dictionary hiện đại:** Phương thức an toàn `.get()`, `.setdefault()` và toán tử gộp từ điển `|` (PEP 584).
4. **Đại số Tập hợp (Set Operations):** Hội (`|`), Giao (`&`), Hiệu (`-`), và Hiệu đối xứng (`^`).

---

## 💡 1. Nguyên Lý Bảng Băm (Hash Table) Là Gì?

### 1.1. So sánh List vs Dictionary:
- Giả sử bạn có 1 triệu người. Bạn muốn tìm xem người tên "Bảo Ngọc" có trong danh sách không:
  - **Với List**: Python phải đi từ người số 1, người số 2, người số 3... đến tận người số 1,000,000 để so sánh tên (Độ phức tạp $O(n)$ - Rất chậm!).
  - **Với Dictionary / Set**: Python dùng một hàm toán học gọi là **Hàm băm (Hash Function)** để biến chuỗi `"Bảo Ngọc"` thành một con số địa chỉ ô nhớ ngay tức thì. Sau đó nó nhảy thẳng tới đúng ô nhớ đó để lấy kết quả (Độ phức tạp $O(1)$ - **Mất đúng 0.000001 giây**)!

```text
Khóa (Key): "Bảo Ngọc"  ──[ Hàm băm hash() ]──>  Địa chỉ ô nhớ: #849204  ──>  Giá trị: 23 tuổi
```

### 1.2. Tại sao Khóa của Dictionary BẮT BUỘC phải Bất biến (Hashable)?
Để hàm băm hoạt động chính xác, vị trí ô nhớ của khóa không bao giờ được phép thay đổi:
- `int`, `float`, `str`, `tuple` ➔ Bất biến ➔ **Làm Khóa được**.
- `list`, `dict`, `set` ➔ Có thể bị thêm bớt phần tử ➔ **KHÔNG THỂ làm Khóa!**

```python
# Hợp lệ: Dùng tuple làm khóa
toa_do = {(21.0, 105.8): "Hà Nội"}  # ✅ Hợp lệ

# Không hợp lệ: Cố dùng List làm khóa
# toa_do = {[21.0, 105.8]: "Hà Nội"}
# ❌ LỖI NGAY: TypeError: unhashable type: 'list'
```

---

## 📖 2. Các Kỹ Thuật Dictionary Hiện Đại

### 2.1. Truy xuất an toàn với `.get()`
Đừng bao giờ dùng `dict[key]` nếu bạn không chắc chắn 100% khóa đó tồn tại:
```python
cau_hinh = {"theme": "dark", "zoom": 120}

# ❌ Nguy hiểm: Sập chương trình nếu khóa không có
# print(cau_hinh["language"])  # KeyError: 'language'

# ✅ Chuẩn mực: Dùng .get() với giá trị dự phòng mặc định
ngon_ngu = cau_hinh.get("language", "vi-VN (mặc định)")
print(ngon_ngu)  # In ra: vi-VN (mặc định)
```

### 2.2. Toán tử Hợp nhất Từ điển `|` và `|=` (PEP 584)
Từ Python 3.9+, bạn có thể gộp 2 từ điển bằng dấu gạch đứng `|`:
```python
cau_hinh_mac_dinh = {"theme": "light", "font": 14, "auto_save": True}
cau_hinh_nguoi_dung = {"theme": "dark", "zoom": 120}

# Bên phải (nguoi_dung) sẽ ghi đè các khóa trùng lặp của bên trái (mac_dinh):
cau_hinh_tong_hop = cau_hinh_mac_dinh | cau_hinh_nguoi_dung
# Kết quả: {'theme': 'dark', 'font': 14, 'auto_save': True, 'zoom': 120}
```

---

## 🧮 3. Đại Số Tập Hợp (Set Operations) Toàn Tập

Tập hợp (`set`) đại diện cho các tập hợp trong toán học: **Tự động lọc trùng lặp và hỗ trợ các phép toán Venn cực mạnh**:

```python
backend = {"Python", "PostgreSQL", "Docker", "Redis"}
frontend = {"HTML", "CSS", "JavaScript", "Docker"}
```

```text
[Backend: Python, PostgreSQL, Redis] ──( Docker )── [Frontend: HTML, CSS, JavaScript]
```

1. **Phép Giao (`&` - Intersection)**: Những kỹ năng **cả 2 bên đều có**:
   ```python
   backend & frontend  # {'Docker'}
   ```
2. **Phép Hội (`|` - Union)**: **Toàn bộ** các kỹ năng gộp lại (không tính trùng):
   ```python
   backend | frontend  # {'Python', 'PostgreSQL', 'Docker', 'Redis', 'HTML', 'CSS', 'JavaScript'}
   ```
3. **Phép Hiệu (`-` - Difference)**: Kỹ năng **chỉ thuộc về Backend** mà Frontend không hề có:
   ```python
   backend - frontend  # {'Python', 'PostgreSQL', 'Redis'}
   ```
4. **Phép Hiệu đối xứng (`^` - Symmetric Difference)**: Kỹ năng **chỉ thuộc về riêng 1 trong 2 bên** (loại bỏ phần giao nhau):
   ```python
   backend ^ frontend  # {'Python', 'PostgreSQL', 'Redis', 'HTML', 'CSS', 'JavaScript'}
   ```

---

## 📥📤 4. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 02_dictionary_va_set.py

def demo_dictionary_hien_dai() -> None:
    print("\n--- 1. TỪ ĐIỂN (DICTIONARY): TRA CỨU VÀ HỢP NHẤT ---")
    cau_hinh_goc = {"theme": "light", "font_size": 14, "auto_save": True}
    cau_hinh_nguoi_dung = {"theme": "dark", "zoom": 120}

    print(f"--- INPUT ---:")
    print(f"  * Gốc : {cau_hinh_goc}")
    print(f"  * User: {cau_hinh_nguoi_dung}")

    print("--- OUTPUT ---:")
    # Hợp nhất từ điển với PEP 584
    cau_hinh_cuoi = cau_hinh_goc | cau_hinh_nguoi_dung
    print(f"  * Hợp nhất (goc | user) : {cau_hinh_cuoi}")

    # Truy cập an toàn với get()
    lang = cau_hinh_cuoi.get("language", "vi-VN (mặc định)")
    print(f"  * Đọc an toàn khóa 'language': {lang}")


def demo_tap_hop_set() -> None:
    print("\n--- 2. TẬP HỢP (SET): PHÉP TOÁN TOÁN HỌC ---")
    danh_sach_trung = [1, 2, 2, 3, 4, 4, 4, 5]
    backend = {"Python", "PostgreSQL", "Docker", "Redis"}
    frontend = {"HTML", "CSS", "JavaScript", "Docker"}

    print(f"--- INPUT ---:")
    print(f"  * Danh sách trùng lặp : {danh_sach_trung}")
    print(f"  * Kỹ năng Backend     : {backend}")
    print(f"  * Kỹ năng Frontend    : {frontend}")

    print("--- OUTPUT ---:")
    # Khử trùng lặp
    print(f"  * Khử trùng lặp qua set(): {set(danh_sach_trung)}")
    print(f"  * Giao (&) - Kỹ năng chung            : {backend & frontend}")
    print(f"  * Hội (|) - Tổng hợp tất cả           : {backend | frontend}")
    print(f"  * Hiệu (-) - Chỉ riêng Backend có     : {backend - frontend}")
    print(f"  * Hiệu đối xứng (^) - Chỉ thuộc 1 bên : {backend ^ frontend}")


if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 02: TỪ ĐIỂN (DICT) VÀ TẬP HỢP (SET)")
    print("=" * 70)
    demo_dictionary_hien_dai()
    demo_tap_hop_set()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

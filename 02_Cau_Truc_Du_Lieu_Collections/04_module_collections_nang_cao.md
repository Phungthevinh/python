# 📘 BÀI 04: CÁC CẤU TRÚC DỮ LIỆU NÂNG CAO TRONG MODULE COLLECTIONS

---

## 💡 1. Tại Sao Cần Module `collections`?

Dù `list`, `dict`, `set` đã rất tuyệt vời, nhưng trong thực tế có những bài toán bạn phải viết đi viết lại nhiều dòng code nhàm chán:
- Đếm xem mỗi từ xuất hiện bao nhiêu lần.
- Gom nhóm dữ liệu mà không muốn bị lỗi `KeyError`.
- Hàng đợi nhận dữ liệu tự xóa cái cũ khi bị tràn.

Python cung cấp sẵn module **`collections`** (đi kèm sẵn trong máy, không cần cài thêm) với các công cụ chuyên dụng cực kỳ mạnh mẽ!

---

## 🧰 2. Ba Công Cụ Tuyệt Vời Nhất Cần Biết

### 2.1. `Counter`: Chiếc máy đếm tự động
```python
from collections import Counter

danh_sach = ["cam", "táo", "cam", "xoài", "cam", "táo"]
dem = Counter(danh_sach)
print(dem) 
# In ra: Counter({'cam': 3, 'táo': 2, 'xoài': 1})
print(dem.most_common(1))  # Món xuất hiện nhiều nhất: [('cam', 3)]
```

### 2.2. `defaultdict`: Từ điển không bao giờ báo lỗi `KeyError`
Nếu chìa khóa chưa tồn tại, nó sẽ **tự động khởi tạo giá trị mặc định** (ví dụ danh sách rỗng `[]` hoặc số 0):
```python
from collections import defaultdict

# Khởi tạo mặc định là list
nhan_vien_phong = defaultdict(list)
nhan_vien_phong["Kỹ thuật"].append("An")
nhan_vien_phong["Kỹ thuật"].append("Bình")
# Không bị lỗi KeyError, tự động gom nhóm!
```

### 2.3. `deque`: Hàng đợi hai đầu siêu tốc
Thêm và xóa phần tử ở **cả đầu và cuối** với tốc độ chớp nhoáng $O(1)$:
```python
from collections import deque

hang_doi = deque(maxlen=3)  # Bộ đệm tối đa 3 phần tử
hang_doi.append(1)
hang_doi.append(2)
hang_doi.append(3)
hang_doi.append(4)  # Đầy rồi -> Tự động đẩy số 1 ra ngoài!
print(hang_doi)     # deque([2, 3, 4], maxlen=3)
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 04_module_collections_nang_cao.py
from collections import Counter, defaultdict

# --- INPUT ---
don_hang_trong_ngay = [
    ("Hà Nội", "Bàn phím cơ"),
    ("TP.HCM", "Chuột không dây"),
    ("Hà Nội", "Màn hình"),
    ("Đà Nẵng", "Tai nghe"),
    ("Hà Nội", "Chuột không dây"),
]

print("--- INPUT ---: Danh sách các đơn hàng phát sinh trong ngày")
for tinh, sp in don_hang_trong_ngay:
    print(f"  * Tỉnh: {tinh:<10} | Món: {sp}")

# --- XỬ LÝ ---
# 1. Gom nhóm đơn hàng theo Tỉnh thành bằng defaultdict
don_theo_tinh = defaultdict(list)
# 2. Đếm số lượng sản phẩm bán chạy nhất bằng Counter
dem_san_pham = Counter()

for tinh, sp in don_hang_trong_ngay:
    don_theo_tinh[tinh].append(sp)
    dem_san_pham[sp] += 1

# --- OUTPUT ---
print("\n--- OUTPUT ---")
print("1. Phân bổ đơn hàng theo tỉnh thành:")
for tinh, ds in don_theo_tinh.items():
    print(f"  -> {tinh:<10}: {len(ds)} đơn ({', '.join(ds)})")

print(f"\n2. Món hàng bán chạy nhất: {dem_san_pham.most_common(1)[0][0]} ({dem_san_pham.most_common(1)[0][1]} lượt mua)")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Danh sách các đơn hàng phát sinh trong ngày
  * Tỉnh: Hà Nội     | Món: Bàn phím cơ
  * Tỉnh: TP.HCM     | Món: Chuột không dây
  * Tỉnh: Hà Nội     | Món: Màn hình
  * Tỉnh: Đà Nẵng    | Món: Tai nghe
  * Tỉnh: Hà Nội     | Món: Chuột không dây

--- OUTPUT ---
1. Phân bổ đơn hàng theo tỉnh thành:
  -> Hà Nội    : 3 đơn (Bàn phím cơ, Màn hình, Chuột không dây)
  -> TP.HCM    : 1 đơn (Chuột không dây)
  -> Đà Nẵng   : 1 đơn (Tai nghe)

2. Món hàng bán chạy nhất: Chuột không dây (2 lượt mua)
```


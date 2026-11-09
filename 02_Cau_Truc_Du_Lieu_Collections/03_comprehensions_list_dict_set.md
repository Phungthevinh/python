# 📘 BÀI 03: COMPREHENSIONS (VIẾT CODE GỌN GÀNG ĐẬM CHẤT PYTHON)

---

## 💡 1. Comprehension Là Gì? (Hình Ảnh Băng Chuyền Tự Động)

Hãy tưởng tượng bạn có một rổ táo, một số quả xanh, một số quả đỏ. Bạn muốn:
1. Nhặt riêng những quả **táo đỏ**.
2. Rửa sạch và **gọt vỏ** chúng rồi bỏ vào đĩa mới.

- **Cách làm thông thường (viết 5 dòng lặp):**
  ```python
  dia_moi = []
  for qua in ro_tao:
      if qua.mau == "do":
          dia_moi.append(qua.got_vo())
  ```
- **Cách làm phong cách Python (Comprehension - 1 dòng duy nhất):**
  ```python
  dia_moi = [qua.got_vo() for qua in ro_tao if qua.mau == "do"]
  ```

Comprehension giống như một **băng chuyền tự động** vừa lọc vừa biến đổi dữ liệu siêu tốc và cực kỳ trực quan!

---

## 📐 2. Công Thức Thần Thánh Của List Comprehension

```text
[ <biểu_thức_muốn_lấy>  for  <biến>  in  <danh_sách>  if  <điều_kiện_lọc> ]
```

### Ví dụ 1: Tạo danh sách bình phương các số từ 1 đến 5:
```python
binh_phuong = [x**2 for x in range(1, 6)]
# Kết quả: [1, 4, 9, 16, 25]
```

### Ví dụ 2: Chỉ lấy các số chẵn trong dãy:
```python
so_chan = [x for x in range(1, 11) if x % 2 == 0]
# Kết quả: [2, 4, 6, 8, 10]
```

---

## 🗂️ 3. Dict Comprehension (Tạo Từ Điển Tự Động)

Bạn cũng có thể tạo từ điển siêu nhanh:
```python
ten_hoc_sinh = ["an", "binh", "chi"]
# Tạo từ điển tên viết hoa -> độ dài tên:
do_dai = {ten.title(): len(ten) for ten in ten_hoc_sinh}
# Kết quả: {'An': 2, 'Binh': 4, 'Chi': 3}
```

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 03_comprehensions_list_dict_set.py

# --- INPUT ---
danh_sach_gia_usd = [10.0, 25.5, 50.0, 100.0, 5.0]
ty_gia_vnd = 25_000

print("--- INPUT ---")
print(f"Giá sản phẩm (USD): {danh_sach_gia_usd}")
print(f"Tỷ giá quy đổi: {ty_gia_vnd:,} VND / 1 USD")

# --- XỬ LÝ: CHUYỂN SANG TIỀN VIỆT VÀ CHỈ LẤY CÁC MÓN TRÊN 500,000 VND ---
gia_vnd_cao_cap = [
    gia * ty_gia_vnd 
    for gia in danh_sach_gia_usd 
    if (gia * ty_gia_vnd) >= 500_000
]

# --- OUTPUT ---
print("\n--- OUTPUT ---")
print("Các món hàng cao cấp (trên 500k VND):")
for gia in gia_vnd_cao_cap:
    print(f"  * {gia:,.0f} VND")
```

### Kết quả in ra:
```text
--- INPUT ---
Giá sản phẩm (USD): [10.0, 25.5, 50.0, 100.0, 5.0]
Tỷ giá quy đổi: 25,000 VND / 1 USD

--- OUTPUT ---
Các món hàng cao cấp (trên 500k VND):
  * 637,500 VND
  * 1,250,000 VND
  * 2,500,000 VND
```

---

## ⚠️ 5. Lời Khuyên Về Khả Năng Đọc Hiểu Code (Readability)

> [!TIP]
> **Đừng lạm dụng Comprehension quá phức tạp!**  
> Nếu một biểu thức Comprehension có đến 3 vòng for lồng nhau và nhiều điều kiện `if ... else` phức tạp khiến bạn phải mất 2 phút mới đọc hiểu được, hãy quay lại dùng vòng lặp `for` truyền thống. Triết lý của Python là: **Đơn giản và dễ đọc luôn tốt hơn là viết tắt cố tỏ ra thông minh!**


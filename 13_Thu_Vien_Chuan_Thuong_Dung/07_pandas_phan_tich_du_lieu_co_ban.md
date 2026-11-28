# 📊 BÀI 07: NHẬP MÔN PHÂN TÍCH DỮ LIỆU VỚI PANDAS (VÀ GIẢI PHÁP THAY THẾ THƯ VIỆN CHUẨN)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình đang có **một bảng tính Excel chứa 1,000,000 dòng bán hàng**. Nếu bạn mở bằng phần mềm Excel truyền thống, máy tính sẽ bắt đầu quay vòng tròn, đơ màn hình và sập nguồn! Nhưng với **Pandas** trong Python, bạn có thể nạp toàn bộ 1 triệu dòng đó vào RAM trong 1 giây, lọc ra các đơn hàng trên 500k, tính tổng doanh thu theo từng tỉnh thành chỉ bằng đúng **2 dòng code**!

---

## 1. Khái Niệm Là Gì & Tại Sao Pandas Thống Trị Ngành Khoa Học Dữ Liệu?

Python là ngôn ngữ số 1 thế giới về Trí tuệ Nhân tạo (AI) và Khoa học Dữ liệu (Data Science). Trái tim của hệ sinh thái dữ liệu đó chính là bộ tứ:
- **`pandas`**: Thao tác bảng biểu, làm sạch dữ liệu, phân tích nhóm (Groupby).
- **`numpy`**: Tính toán ma trận số học siêu tốc.
- **`matplotlib` / `seaborn`**: Trực quan hóa dữ liệu thành các biểu đồ cột, tròn, đường thẳng tuyệt đẹp.
- **`scikit-learn`**: Xây dựng mô hình học máy Machine Learning.

Hai cấu trúc dữ liệu linh hồn của Pandas:
1. **`Series`**: Một cột dữ liệu đơn lẻ (kèm nhãn Index).
2. **`DataFrame`**: Một bảng dữ liệu 2 chiều hoàn chỉnh gồm nhiều hàng và nhiều cột (giống hệt 1 sheet Excel hoặc 1 bảng SQL).

---

## 2. Bảng Cú Pháp Thao Tác Dữ Liệu Kinh Điển Trong Pandas

| Cú pháp Pandas | Ý nghĩa thao tác | Tương đương trong SQL / Excel |
| :--- | :--- | :--- |
| `df = pd.read_csv("file.csv")` | Đọc tệp CSV vào bảng DataFrame | Mở file Excel |
| `df.head(5)` / `df.tail(5)` | Xem 5 dòng đầu tiên / 5 dòng cuối cùng | Xem lướt dữ liệu |
| `df.shape` | Trả về tuple số lượng `(hàng, cột)` | Đếm kích thước bảng |
| `df.info()` | Xem kiểu dữ liệu từng cột và kiểm tra ô rỗng (Null/NaN) | Kiểm tra cấu trúc |
| `df.describe()` | Thống kê nhanh: đếm, trung bình, min, max, độ lệch chuẩn | Báo cáo tóm tắt |
| `df[df["gia"] > 100000]` | Lọc các dòng thỏa mãn điều kiện | `WHERE gia > 100000` |
| `df.groupby("danh_muc")["tien"].sum()` | Gom nhóm theo danh mục và tính tổng tiền | `GROUP BY danh_muc SELECT SUM(tien)` |
| `df.sort_values(by="tien", ascending=False)` | Sắp xếp bảng theo cột tiền giảm dần | `ORDER BY tien DESC` |
| `df.to_csv("out.csv", index=False)` | Xuất kết quả đã xử lý ra file CSV mới | Lưu file |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi nằm tại `07_pandas_phan_tich_du_lieu_co_ban.py`. Tệp tin này được thiết kế thông minh: nếu máy bạn chưa cài Pandas, nó sẽ tự động chạy phiên bản mô phỏng bằng thư viện chuẩn (`collections` + `statistics`) để bạn hiểu bản chất trước khi cài!

### 3.1. Code chuẩn sử dụng Pandas (đồng bộ dữ liệu với file `.py`)
```python
import pandas as pd

# 1. Tạo DataFrame từ từ điển dữ liệu (khớp dữ liệu DU_LIEU_CSV trong file .py)
du_lieu = {
    "ten": ["Bánh mì", "Phở", "Cà phê", "Trà sữa", "Cơm tấm", "Bún chả"],
    "nhom": ["Ăn sáng", "Ăn sáng", "Đồ uống", "Đồ uống", "Ăn trưa", "Ăn trưa"],
    "so_luong": [10, 5, 20, 8, 12, 6],
    "don_gia": [15000, 45000, 25000, 35000, 40000, 50000],
}

df = pd.DataFrame(du_lieu)

# 2. Tạo cột mới: Thành tiền = Số lượng * Đơn giá
df["thanh_tien"] = df["so_luong"] * df["don_gia"]

# 3. Lọc các món có thành tiền trên 300,000 VND
mon_doanh_thu_cao = df[df["thanh_tien"] > 300000]
print("Món doanh thu cao:\n", mon_doanh_thu_cao[["ten", "thanh_tien"]])

# 4. Doanh thu theo từng nhóm
doanh_thu_nhom = df.groupby("nhom")["thanh_tien"].sum()
print("\nTổng doanh thu theo nhóm:\n", doanh_thu_nhom)
```
**Output tương ứng:**
```text
Món doanh thu cao:
        ten  thanh_tien
2   Cà phê      500000
4  Cơm tấm      480000

Tổng doanh thu theo nhóm:
 nhom
Ăn sáng    375000
Ăn trưa    780000
Đồ uống    780000
Name: thanh_tien, dtype: int64
```

> [!TIP]
> **Cập nhật lớn trong pandas 3.0 (ra mắt 01/2026):**
> - **Copy-on-Write (CoW) bật mặc định & vĩnh viễn:** Loại bỏ hoàn toàn sự mơ hồ giữa "view" và "copy"; cảnh báo `SettingWithCopyWarning` đã bị xóa bỏ.
> - **Kiểu chuỗi `str` mặc định (Arrow-backed):** Thay cho `object` chậm và tốn RAM trước đây (cài thêm `pyarrow` để đạt hiệu năng tối đa).
> - **Cú pháp `pd.col()` mới:** Cho phép viết biểu thức cột gọn gàng như `df.assign(thanh_tien=pd.col("so_luong") * pd.col("don_gia"))` thay vì `lambda`.
> - **Múi giờ mặc định dùng `zoneinfo`** của thư viện chuẩn thay vì `pytz`.

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên dấu ngoặc tròn khi kết hợp nhiều điều kiện lọc
```python
# ❌ LỖI CÚ PHÁP:
df[df["gia"] > 100 & df["sl"] > 5] # Lỗi vì toán tử bitwise & ưu tiên cao hơn >!

# ✅ CÁCH VIẾT ĐÚNG: Luôn bọc từng biểu thức con trong cặp dấu ngoặc tròn ( )
df[(df["gia"] > 100) & (df["sl"] > 5)]
```

### ⚠️ Bẫy 2: Gán dây chuyền (Chained Assignment) & Copy-on-Write trên pandas 3.0
Trong **pandas 3.0+**, cơ chế **Copy-on-Write (CoW)** được bật vĩnh viễn (cảnh báo `SettingWithCopyWarning` cũ đã bị loại bỏ). Mọi lát cắt (subset) hành xử như một bản sao độc lập, nên **gán dây chuyền sẽ KHÔNG thay đổi `df` gốc (hoặc báo lỗi)**:
```python
# ❌ SAI (Chained Assignment - không cập nhật df gốc trong pandas 3.0!):
df[df["don_gia"] > 30000]["giam_gia"] = 10

# ✅ CÁCH VIẾT CHUẨN (Dùng .loc để sửa trực tiếp trên df gốc):
df.loc[df["don_gia"] > 30000, "giam_gia"] = 10
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Đọc tệp CSV và xử lý dữ liệu bị khuyết (Missing Values)
Cho bảng điểm sinh viên có chứa một số ô bị rỗng (`NaN`). Hãy nêu 2 cách xử lý:
1. Xóa bỏ tất cả các hàng có chứa ô rỗng.
2. Điền giá trị điểm trung bình của cả lớp vào các ô bị rỗng.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import pandas as pd
import numpy as np

# Tạo bảng mẫu có ô khuyết
df = pd.DataFrame({
    "ten": ["An", "Bình", "Cường", "Dung"],
    "diem": [8.5, np.nan, 9.0, np.nan]
})

# Cách 1: Xóa bỏ dòng khuyết bằng dropna()
df_sach = df.dropna()
print("Bảng sau khi xóa dòng khuyết:\n", df_sach)

# Cách 2: Điền giá trị trung bình vào ô khuyết bằng fillna()
diem_tb = df["diem"].mean() # 8.75
df_dien = df.copy()
df_dien["diem"] = df_dien["diem"].fillna(diem_tb)
print("\nBảng sau khi điền điểm trung bình:\n", df_dien)
```
</details>

---

### 📝 Bài tập 2: Tìm top 3 khách hàng chi tiêu nhiều nhất
Cho bảng nhật ký giao dịch:
```python
giao_dich = pd.DataFrame({
    "khach_hang": ["An", "Bình", "An", "Chi", "Bình", "An", "Dũng"],
    "so_tien": [100000, 250000, 400000, 150000, 300000, 200000, 50000]
})
```
Hãy tính tổng số tiền từng khách hàng đã chi tiêu và in ra Top 3 khách hàng chịu chi nhất.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import pandas as pd

giao_dich = pd.DataFrame({
    "khach_hang": ["An", "Bình", "An", "Chi", "Bình", "An", "Dũng"],
    "so_tien": [100000, 250000, 400000, 150000, 300000, 200000, 50000]
})

# Gom nhóm theo khách hàng, tính tổng tiền, sắp xếp giảm dần và lấy top 3
top_3 = (
    giao_dich.groupby("khach_hang")["so_tien"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
)

print("🏆 TOP 3 KHÁCH HÀNG VIP:")
for rank, (ten, tong) in enumerate(top_3.items(), start=1):
    print(f"  #{rank}. {ten:<10}: {tong:>10,} VND")
```
</details>

---

### 📝 Bài tập 3: Xuất báo cáo sang định dạng Excel và CSV
Sau khi xử lý và tính toán bảng DataFrame `df_ket_qua`, hãy viết lệnh để:
1. Xuất ra file `ket_qua.csv` (dùng mã hóa UTF-8 tiếng Việt, không lưu cột chỉ số index).
2. Xuất ra file Excel `ket_qua.xlsx`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
# Xuất CSV: utf-8-sig giúp mở bằng Excel trên Windows không bao giờ bị lỗi font tiếng Việt!
df.to_csv("ket_qua.csv", index=False, encoding="utf-8-sig")

# Xuất Excel: Cần cài đặt openpyxl (pip install openpyxl)
# df.to_excel("ket_qua.xlsx", index=False, sheet_name="BaoCao")
print("✅ Xuất dữ liệu thành công!")
```
</details>


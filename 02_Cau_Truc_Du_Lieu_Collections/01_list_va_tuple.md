# 📘 BÀI 01: TOÀN TẬP DANH SÁCH (LIST) VÀ BỘ KHÔNG ĐỔI (TUPLE)

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ làm chủ 2 cấu trúc tuần tự quan trọng nhất của Python:
1. **Bản chất bộ nhớ:** Tại sao List lại có thể co giãn kích thước (Mutable) trong khi Tuple bị khóa cứng (Immutable)?
2. **Kỹ thuật cắt lát mảng (Slicing) từ cơ bản đến đỉnh cao:** `[start:stop:step]`, chỉ số âm và đảo ngược danh sách `[::-1]`.
3. **Kỹ thuật giải nén mở rộng (Extended Unpacking) với dấu sao `*rest`**.
4. **Sắp xếp nâng cao với hàm ẩn danh `lambda` và tham số `key`**.
5. **Hiểu về độ phức tạp thời gian ($O(1)$ vs $O(n)$)** khi thao tác trên List.

---

## 💡 1. Khái Niệm & Bản Chất Bộ Nhớ: List vs Tuple

| Đặc tính | Danh sách (List `[]`) | Bộ không đổi (Tuple `()`) |
| :--- | :--- | :--- |
| **Tính khả biến** | **Khả biến (Mutable)**: Có thể thêm, sửa, xóa phần tử bất cứ lúc nào. | **Bất biến (Immutable)**: Sau khi tạo thì vĩnh viễn không thể sửa đổi. |
| **Hình ảnh đời thực** | Đoàn tàu hỏa có thể móc thêm hoặc tháo bớt toa. | Khối bê tông đúc khuôn hoặc bức tranh phong cảnh niêm phong. |
| **Tốc độ & Bộ nhớ** | Chiếm nhiều RAM hơn vì phải dự phòng ô nhớ để mở rộng. | Nhẹ hơn, chiếm ít RAM hơn, tốc độ đọc nhanh hơn List ~15-20%. |
| **Làm khóa Dictionary**| ❌ **KHÔNG THỂ** (vì có thể bị thay đổi giá trị). | ✅ **CÓ THỂ** (vì bất biến nên có mã băm Hashable). |

```python
# List: Thêm sửa thoải mái
ds = [1, 2, 3]
ds.append(4)  # ✅ [1, 2, 3, 4]

# Tuple: Bất biến
tp = (1, 2, 3)
# tp.append(4)  # ❌ LỖI NGAY: AttributeError: 'tuple' object has no attribute 'append'
```

---

## ✂️ 2. Kỹ Thuật Cắt Lát (Slicing) Siêu Cấp: `[start : stop : step]`

Công thức cắt lát của Python là vũ khí cực kỳ lợi hại:
```text
Cú pháp: danh_sach [ bắt_đầu : kết_thúc : bước_nhảy ]
Lưu ý: Luôn lấy từ 'bắt_đầu' đến sát 'kết_thúc' (không bao gồm vị trí kết thúc).
```

Giả sử ta có danh sách: `ds = [10, 20, 30, 40, 50, 60, 70, 80]`

```text
Vị trí dương:    0   1   2   3   4   5   6   7
Phần tử:       [10, 20, 30, 40, 50, 60, 70, 80]
Vị trí âm:      -8  -7  -6  -5  -4  -3  -2  -1
```

- **`ds[2:6]`**: Lấy từ index 2 đến index 5 ➔ `[30, 40, 50, 60]`.
- **`ds[:3]`**: Bỏ trống 'bắt đầu' nghĩa là lấy từ đầu tiên đến sát 3 ➔ `[10, 20, 30]`.
- **`ds[4:]`**: Bỏ trống 'kết thúc' nghĩa là lấy từ 4 đến hết ➔ `[50, 60, 70, 80]`.
- **`ds[::2]`**: Lấy từ đầu đến cuối nhưng nhảy cóc 2 bước một lần ➔ `[10, 30, 50, 70]`.
- **`ds[::-1]`**: Bước nhảy `-1` (đi lùi từ cuối về đầu) ➔ **Đảo ngược mảng**: `[80, 70, 60, 50, 40, 30, 20, 10]`.
- **`ds[:]`**: Tạo ra một bản sao nông (Shallow Copy) độc lập của danh sách.

---

## 📦 3. Kỹ Thuật Giải Nén Mở Rộng (Extended Unpacking Với `*`)

Khi bạn có một danh sách hoặc tuple nhiều phần tử và muốn bóc tách nhanh:

```python
bang_diem = (10, 8, 9, 7, 6, 10, 9)

# Giải nén truyền thống: Số biến phải bằng đúng số phần tử (rất bất tiện)
# Giải nén mở rộng với dấu sao *:
diem_dau, *diem_giua, diem_cuoi = bang_diem

print(diem_dau)   # 10 (phần tử đầu tiên)
print(diem_giua)  # [8, 9, 7, 6, 10] (Tất cả phần tử ở giữa tự động gom thành 1 List!)
print(diem_cuoi)  # 9 (phần tử cuối cùng)
```

---

## 🔀 4. Sắp Xếp Nâng Cao Với `sorted()` Và `key=lambda`

Khi bạn có một danh sách các Dictionary phức tạp và muốn sắp xếp theo tiêu chí riêng:

```python
sinh_vien = [
    {"ten": "Minh", "gpa": 3.8},
    {"ten": "Lan",  "gpa": 3.95},
    {"ten": "Huy",  "gpa": 3.2},
]

# ❓ lambda s: s["gpa"] nghĩa là gì?
# Đây là một hàm ngắn gọn (hàm ẩn danh). Nó nói với Python rằng:
# "Hãy nhìn vào trường 'gpa' của từng sinh viên s để làm tiêu chí so sánh xếp hạng!"
sv_xep_hang = sorted(sinh_vien, key=lambda s: s["gpa"], reverse=True)
# reverse=True nghĩa là xếp từ cao xuống thấp (giảm dần)
```

---

## ⚡ 5. Hiệu Năng: Cạm Bẫy $O(1)$ vs $O(n)$ Trên List

> [!TIP]
> - **`ds.append(x)` (Thêm vào cuối): Tốc độ $O(1)$ chớp nhoáng.** Python chỉ việc đặt phần tử vào ô nhớ tiếp theo đã dự phòng sẵn.
> - **`ds.insert(0, x)` (Chèn vào đầu danh sách): Tốc độ $O(n)$ rất chậm!** Bởi vì Python phải dời toàn bộ $n$ phần tử phía sau sang phải 1 bước để nhường chỗ trống ở đầu.
> - *Nếu bạn cần thường xuyên thêm/xóa phần tử ở đầu mảng, hãy dùng `collections.deque` thay vì `list`!*

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 01_list_va_tuple.py

def demo_list_thao_tac() -> None:
    print("\n--- 1. LIST: KHẢ BIẾN VÀ KỸ THUẬT SLICING ---")
    ds: list[int] = [10, 20, 30, 40, 50, 60, 70, 80]
    print(f"--- INPUT ---: Danh sách gốc ds = {ds}")
    print("--- OUTPUT ---:")
    print(f"  * Lấy phần tử đầu (index 0)     : {ds[0]}")
    print(f"  * Lấy phần tử cuối (index -1)    : {ds[-1]}")
    print(f"  * Cắt từ vị trí 2 đến 5 (ds[2:6]): {ds[2:6]}")
    print(f"  * Lấy nhảy cóc bước 2 (ds[::2])  : {ds[::2]}")
    print(f"  * Đảo ngược danh sách (ds[::-1]) : {ds[::-1]}")

    # Đột biến List tại chỗ (In-place Mutation)
    ds.append(90)
    ds.insert(2, 25)
    da_lay = ds.pop()
    print(f"  * Sau khi append(90), insert(2, 25), pop() -> Lấy ra: {da_lay}")
    print(f"  * Danh sách sau thay đổi: {ds}")


def demo_tuple_va_unpacking() -> None:
    print("\n--- 2. TUPLE VÀ KỸ THUẬT UNPACKING HIỆN ĐẠI ---")
    toa_do: tuple[int, int, str] = (100, 200, "Điểm A")
    danh_sach_diem = (10, 8, 9, 7, 6, 10, 9)

    print(f"--- INPUT ---: toa_do = {toa_do}, danh_sach_diem = {danh_sach_diem}")
    print("--- OUTPUT ---:")
    # Giải nén cơ bản
    x, y, nhan = toa_do
    print(f"  * Giải nén tọa độ: x={x}, y={y}, nhãn='{nhan}'")

    # Giải nén mở rộng với *
    diem_dau, *diem_giua, diem_cuoi = danh_sach_diem
    print(f"  * Điểm đầu tiên  : {diem_dau}")
    print(f"  * Các điểm ở giữa: {diem_giua} (Tự động thu gom thành List)")
    print(f"  * Điểm cuối cùng : {diem_cuoi}")


def demo_sap_xep_tuy_bien() -> None:
    print("\n--- 3. SẮP XẾP TÙY BIẾN VỚI SORTED() VÀ KEY=LAMBDA ---")
    sinh_vien = [
        {"ten": "Minh", "tuoi": 21, "gpa": 3.8},
        {"ten": "Lan",  "tuoi": 19, "gpa": 3.95},
        {"ten": "Huy",  "tuoi": 22, "gpa": 3.2},
    ]
    print("--- INPUT ---: Danh sách sinh viên:")
    for sv in sinh_vien:
        print(f"  * {sv}")

    print("--- OUTPUT ---: Sắp xếp theo GPA giảm dần (reverse=True):")
    sv_theo_gpa = sorted(sinh_vien, key=lambda s: s["gpa"], reverse=True)
    for sv in sv_theo_gpa:
        print(f"  -> {sv['ten']:<6} | GPA: {sv['gpa']}")


if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 01: CẤU TRÚC DANH SÁCH (LIST) VÀ BỘ (TUPLE)")
    print("=" * 70)
    demo_list_thao_tac()
    demo_tuple_va_unpacking()
    demo_sap_xep_tuy_bien()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

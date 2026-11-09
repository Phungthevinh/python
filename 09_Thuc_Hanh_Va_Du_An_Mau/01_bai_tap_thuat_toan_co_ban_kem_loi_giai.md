# 📘 BÀI 01: BÀI TẬP THUẬT TOÁN KINH ĐIỂN CÓ HƯỚNG DẪN GIẢI TỪNG BƯỚC

---

## 🎯 1. Tại Sao Phải Luyện Tập Thuật Toán?

Thuật toán không phải là thứ gì đó cao siêu xa vời. Thuật toán đơn giản là **từng bước suy nghĩ logic để giải quyết một vấn đề trong đời sống một cách nhanh nhất và tốn ít công sức nhất**:
- Ví dụ: Bạn cần tìm một từ trong cuốn từ điển 1,000 trang. Bạn không lật từng trang từ trang 1 đến 1,000 (O(n)), mà bạn mở ra ở giữa rồi phán đoán xem từ đó nằm ở nửa trước hay nửa sau (Tìm kiếm nhị phân $O(\log n)$).

Dưới đây là 3 bài toán phỏng vấn kinh điển được giải thích cực kỳ dễ hiểu bằng Python hiện đại!

---

## 🧩 BÀI TOÁN 1: TWO SUM (TÌM 2 SỐ CÓ TỔNG BẰNG MỤC TIÊU)

### 📌 Đề bài:
Cho một danh sách số nguyên `[2, 7, 11, 15]` và số mục tiêu `target = 9`.  
Hãy tìm vị trí của hai số có tổng cộng lại bằng đúng 9.

### 💡 Ý tưởng đời thực:
- Bạn có số mục tiêu là `9`.
- Bạn cầm số `2` lên: Bạn nghĩ ngay *"Tôi cần tìm thêm số 7 nữa (9 - 2 = 7)"*. Bạn ghi nhớ số 2 vào cuốn sổ tay (Dictionary).
- Đến số `7`: Bạn nhìn vào cuốn sổ tay thấy số `2` đã có sẵn từ trước! Thế là xong bài toán!

```python
def two_sum(danh_sach: list[int], muc_tieu: int) -> tuple[int, int] | None:
    so_tay = {}  # Ghi nhớ: {giá_trị: chỉ_số}
    for vi_tri, so in enumerate(danh_sach):
        so_can_tim = muc_tieu - so
        if so_can_tim in so_tay:
            return (so_tay[so_can_tim], vi_tri)
        so_tay[so] = vi_tri
    return None
```

---

## 🧩 BÀI TOÁN 2: KIỂM TRA DÃY ĐÓNG MỞ NGOẶC HỢP LỆ (VALID PARENTHESES)

### 📌 Đề bài:
Một chuỗi chứa các dấu ngoặc `()`, `[]`, `{}`. Hãy kiểm tra xem các dấu ngoặc có đóng mở đúng thứ tự hay không:
- `"{[()]}"` ➔ **Hợp lệ (True)**
- `"{[(])}"` ➔ **Không hợp lệ (False)** (vì ngoặc tròn mở sau nhưng lại bị ngoặc vuông chen ngang)

### 💡 Ý tưởng đời thực:
- Hãy tưởng tượng một **chồng đĩa (Ngăn xếp - Stack)**:
  - Khi gặp ngoặc mở `(`, `[`, `{`: Bạn đặt một chiếc đĩa lên đỉnh chồng đĩa.
  - Khi gặp ngoặc đóng `)`, `]`, `}`: Bạn nhấc chiếc đĩa trên đỉnh xuống kiểm tra xem có khớp đôi với nó không. Nếu không khớp hoặc đĩa bị rỗng ➔ Sai ngay!
  - Đến cuối cùng, nếu chồng đĩa hết sạch không còn thừa chiếc nào ➔ Đúng hoàn toàn!

```python
def kiem_tra_ngoac(chuoi: str) -> bool:
    cap_ngoac = {")": "(", "}": "{", "]": "["}
    chong_dia = []
    
    for ky_tu in chuoi:
        if ky_tu in cap_ngoac.values():
            chong_dia.append(ky_tu)  # Đặt lên đỉnh
        elif ky_tu in cap_ngoac:
            if not chong_dia or chong_dia.pop() != cap_ngoac[ky_tu]:
                return False
                
    return len(chong_dia) == 0
```

---

## 📥📤 2. Chạy Thử Chương Trình

```python
# --- INPUT ---
nums = [2, 7, 11, 15]
target = 9
chuoi_test_1 = "{[()]}"
chuoi_test_2 = "{[(])}"

print("--- INPUT ---")
print(f"Two Sum: danh_sach = {nums}, target = {target}")
print(f"Chuỗi ngoặc 1: '{chuoi_test_1}'")
print(f"Chuỗi ngoặc 2: '{chuoi_test_2}'")

# --- OUTPUT ---
print("\n--- OUTPUT ---")
print(f"Vị trí hai số Two Sum : {two_sum(nums, target)}")
print(f"Chuỗi 1 có hợp lệ không: {kiem_tra_ngoac(chuoi_test_1)}")
print(f"Chuỗi 2 có hợp lệ không: {kiem_tra_ngoac(chuoi_test_2)}")
```

### Kết quả in ra:
```text
--- INPUT ---
Two Sum: danh_sach = [2, 7, 11, 15], target = 9
Chuỗi ngoặc 1: '{[()]}'
Chuỗi ngoặc 2: '{[(])}'

--- OUTPUT ---
Vị trí hai số Two Sum : (0, 1)
Chuỗi 1 có hợp lệ không: True
Chuỗi 2 có hợp lệ không: False
```


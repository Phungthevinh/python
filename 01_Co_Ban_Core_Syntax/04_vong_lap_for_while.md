# 📘 BÀI 04: VÒNG LẶP FOR VÀ WHILE (LẶP ĐI LẶP LẠI KHÔNG MỆT MỎI)

---

## 💡 1. Tại Sao Lại Cần Vòng Lặp?

Nếu thầy giáo yêu cầu bạn: *"Hãy viết ra màn hình câu 'Em xin hứa không đi học muộn' 100 lần!"*
- **Cách người không biết lập trình làm**: Viết 100 dòng lệnh `print()` mỏi tay.
- **Cách lập trình viên Python làm**: Viết đúng 2 dòng lệnh nhờ **Vòng lặp (Loop)**.

Máy tính có một ưu thế tuyệt đối so với con người: **Nó có thể lặp lại một công việc hàng triệu lần mà không hề biết mệt mỏi hay nhầm lẫn!**

---

## 🔄 2. Hai Loại Vòng Lặp Chính Trong Python

### 2.1. Vòng lặp `for`: Biết trước số lần lặp hoặc duyệt qua danh sách
Dùng hàm `range(n)` để lặp $n$ lần:
```python
# Lặp từ 0 đến 4 (5 lần)
for i in range(5):
    print(f"Lần lặp thứ {i}")
```

Dùng hàm `range(bat_dau, ket_thuc, buoc_nhay)`:
```python
# Đếm từ 1 đến 10, mỗi bước nhảy 2 đơn vị: 1, 3, 5, 7, 9
for so in range(1, 10, 2):
    print(so)
```

Duyệt trực tiếp qua từng phần tử của danh sách:
```python
trai_cay = ["Cam", "Xoài", "Táo"]
for qua in trai_cay:
    print(f"Quả: {qua}")
```

### 2.2. Vòng lặp `while`: Lặp chừng nào điều kiện vẫn còn Đúng
```python
pin = 3
while pin > 0:
    print(f"Điện thoại đang chạy... Pin còn {pin}%")
    pin -= 1  # Giảm pin đi 1 sau mỗi lần lặp

print("Hết pin rồi! Tắt máy.")
```

---

## 🛑 3. Hai Lệnh Điều Khiển Vòng Lặp: `break` và `continue`

- **`break` (Dừng khẩn cấp):** Lập tức đập vỡ vòng lặp, nhảy ra ngoài ngay lập tức.  
  *(Ví dụ: Tìm thấy đồ thất lạc rồi thì ngừng tìm kiếm).*
- **`continue` (Bỏ qua lần này):** Bỏ qua các dòng còn lại của lượt lặp hiện tại để nhảy sang lượt lặp tiếp theo.  
  *(Ví dụ: Đang đếm số, gặp số lẻ thì bỏ qua, chỉ in số chẵn).*

---

## 🛠️ 4. Công Cụ Phụ Trợ Đắc Lực: `enumerate()`

Người mới thường hay viết:
```python
danh_sach = ["An", "Bình", "Chi"]
for i in range(len(danh_sach)):
    print(f"{i + 1}. {danh_sach[i]}")
```
Cách chuẩn phong cách Python là dùng hàm **`enumerate()`** vừa lấy số thứ tự vừa lấy giá trị:
```python
for stt, ten in enumerate(danh_sach, start=1):
    print(f"{stt}. {ten}")
```

---

## 📥📤 5. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 04_vong_lap_for_while.py

# --- INPUT ---
danh_sach_diem = [8.0, 9.5, 4.0, 7.5, 10.0]
print("--- INPUT ---")
print(f"Danh sách điểm kiểm tra: {danh_sach_diem}")

# --- XỬ LÝ: TÍNH TỔNG VÀ TÌM ĐIỂM DƯỚI TRUNG BÌNH ---
tong_diem = 0
co_diem_liet = False

print("\n--- OUTPUT ---")
for stt, diem in enumerate(danh_sach_diem, start=1):
    print(f"  * Học sinh #{stt}: {diem} điểm")
    tong_diem += diem
    if diem < 5.0:
        co_diem_liet = True

diem_trung_binh = tong_diem / len(danh_sach_diem)
print(f"\n=> Điểm trung bình cả lớp: {diem_trung_binh:.2f}")
print(f"=> Trong lớp có bạn nào bị điểm dưới trung bình không? {co_diem_liet}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---
Danh sách điểm kiểm tra: [8.0, 9.5, 4.0, 7.5, 10.0]

--- OUTPUT ---
  * Học sinh #1: 8.0 điểm
  * Học sinh #2: 9.5 điểm
  * Học sinh #3: 4.0 điểm
  * Học sinh #4: 7.5 điểm
  * Học sinh #5: 10.0 điểm

=> Điểm trung bình cả lớp: 7.80
=> Trong lớp có bạn nào bị điểm dưới trung bình không? True
```

---

## ⚠️ 6. Cạm Bẫy Kinh Điển: Vòng Lặp Vô Tận (Infinite Loop)

> [!CAUTION]
> Nếu bạn dùng `while` mà **quên không thay đổi biến điều kiện**, vòng lặp sẽ chạy mãi mãi làm máy tính đơ cứng hoặc quạt tản nhiệt quay vù vù:
> ```python
> i = 1
> while i <= 5:
>     print(i)
>     # Quên mất dòng: i += 1
>     # => i luôn luôn bằng 1, điều kiện 1 <= 5 mãi mãi đúng!
> ```
> **Cách thoát khẩn cấp:** Bấm tổ hợp phím **`Ctrl + C`** trên Terminal để ép dừng chương trình.


# 📘 BÀI 04: VÒNG LẶP FOR VÀ WHILE (LẶP ĐI LẶP LẠI KHÔNG MỆT MỎI)

---

## 💡 1. Tại Sao Lại Cần Vòng Lặp?

### Ẩn dụ đời thực: Chiếc máy chạy bộ & Băng chuyền đóng gói
Nếu thầy giáo yêu cầu bạn: *"Hãy viết ra màn hình câu 'Em xin hứa không đi học muộn' 100 lần!"*
- **Cách người không biết lập trình làm**: Ngồi gõ 100 dòng lệnh `print()` mỏi nhừ tay.
- **Cách lập trình viên Python làm**: Viết đúng 2 dòng lệnh nhờ **Vòng lặp (Loop)**.

Máy tính có một ưu thế tuyệt đối so với con người: **Nó có thể lặp lại một công việc hàng triệu lần mà không hề biết mệt mỏi, chán nản hay nhầm lẫn!**
- **Vòng lặp `for`**: Giống như bạn đặt mục tiêu chạy bộ **đúng 10 vòng quanh sân vận động** (biết trước số vòng hoặc duyệt qua danh sách có sẵn).
- **Vòng lặp `while`**: Giống như bạn chạy bộ **chừng nào pin điện thoại vẫn còn trên 0%** (lặp theo điều kiện, không biết trước sẽ chạy được bao nhiêu vòng).
- **Hàm `zip()`**: Giống như chiếc **khóa kéo áo khoác**, gài hai hàng răng khóa (hai danh sách) ăn khớp song song từng đôi một với nhau!

---

## 🔄 2. Bảng Cú Pháp & Các Lệnh Điều Khiển Vòng Lặp

### 2.1. Vòng lặp `for` và các hàm phụ trợ:
| Cú pháp | Ý nghĩa hoạt động | Ví dụ |
| :--- | :--- | :--- |
| `for i in range(n):` | Lặp lại `n` lần (từ `0` đến `n - 1`) | `for i in range(5):` (lặp 5 lần: 0, 1, 2, 3, 4) |
| `for i in range(start, stop, step):` | Lặp từ `start` đến trước `stop`, bước nhảy `step` | `range(1, 10, 2)` (1, 3, 5, 7, 9) |
| `for item in danh_sach:` | Lần lượt lấy từng phần tử trong danh sách | `for qua in ["Cam", "Xoài"]:` |
| `for idx, item in enumerate(ds, start=1):` | Duyệt đồng thời cả số thứ tự và phần tử | `enumerate(hoc_sinh, start=1)` |
| `for a, b in zip(ds1, ds2, strict=True):` | Ghép đôi duyệt song song 2 danh sách cùng lúc | `zip(ten, diem, strict=True)` |

### 2.2. Vòng lặp `while`: Lặp chừng nào điều kiện còn Đúng
```python
pin = 3
while pin > 0:
    print(f"Điện thoại đang chạy... Pin còn {pin}%")
    pin -= 1  # Giảm pin đi 1 sau mỗi lần lặp

print("Hết pin rồi! Tắt máy.")
```

### 2.3. Các lệnh điều khiển: `break`, `continue` và `for ... else`
- **`break` (Thoát khẩn cấp)**: Lập tức đập vỡ vòng lặp, nhảy ra ngoài ngay lập tức (ví dụ: tìm thấy đồ rồi thì dừng tìm).
- **`continue` (Bỏ qua lượt này)**: Bỏ qua các câu lệnh còn lại của lượt lặp hiện tại để chuyển ngay sang lượt lặp kế tiếp.
- **`for ... else` / `while ... else` (Đặc sản của Python)**: Khối `else` sẽ **CHỈ CHẠY** nếu vòng lặp kết thúc tự nhiên từ đầu đến cuối mà **KHÔNG bị ngắt bởi lệnh `break`** (rất tiện lợi cho bài toán tìm kiếm xem có phần tử hay không)!

---

## 📥📤 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm trong tệp `04_vong_lap_for_while.py`.

```python
# File: 04_vong_lap_for_while.py

# --- INPUT ---
hoc_sinh = ["An", "Bình", "Chi"]
diem_so = [9.0, 8.5, 9.5]

print("--- INPUT ---")
print(f"Danh sách học sinh : {hoc_sinh}")
print(f"Danh sách điểm thi  : {diem_so}")

# --- XỬ LÝ DUYỆT VỚI ENUMERATE VÀ ZIP ---
print("\n--- OUTPUT ---")
print("1. Duyệt số thứ tự với enumerate:")
for stt, ten in enumerate(hoc_sinh, start=1):
    print(f"  * Học sinh #{stt}: {ten}")

print("\n2. Ghép cặp học sinh và điểm với zip:")
for ten, diem in zip(hoc_sinh, diem_so, strict=True):
    print(f"  * Bạn {ten:<6} đạt: {diem} điểm")

# 3. Minh họa for ... else tìm kiếm
so_can_tim = 9.5
for ten, diem in zip(hoc_sinh, diem_so):
    if diem == so_can_tim:
        print(f"\n=> Tìm thấy thủ khoa {ten} đạt điểm {so_can_tim}!")
        break
else:
    print(f"\n=> Không có ai đạt điểm {so_can_tim}!")
```

### Kết quả hiển thị:
```text
--- INPUT ---
Danh sách học sinh : ['An', 'Bình', 'Chi']
Danh sách điểm thi  : [9.0, 8.5, 9.5]

--- OUTPUT ---
1. Duyệt số thứ tự với enumerate:
  * Học sinh #1: An
  * Học sinh #2: Bình
  * Học sinh #3: Chi

2. Ghép cặp học sinh và điểm với zip:
  * Bạn An     đạt: 9.0 điểm
  * Bạn Bình   đạt: 8.5 điểm
  * Bạn Chi    đạt: 9.5 điểm

=> Tìm thấy thủ khoa Chi đạt điểm 9.5!
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Hay Mắc Phải

> [!CAUTION]
> **Cạm bẫy 1: Vòng lặp vô tận (Infinite Loop) trong `while`**
> Nếu bạn quên không cập nhật biến điều kiện, vòng lặp sẽ chạy mãi mãi làm quạt tản nhiệt quay vù vù và treo máy:
> ```python
> i = 1
> while i <= 5:
>     print(i)
>     # Quên mất dòng: i += 1!
> ```
> **Cách thoát khẩn cấp:** Nhấn tổ hợp phím **`Ctrl + C`** trên Terminal để dừng chương trình ngay lập tức.

> [!WARNING]
> **Cạm bẫy 2: Nhầm lẫn chỉ số kết thúc của hàm `range(start, stop)`**
> Hàm `range(1, 5)` chỉ tạo ra các số `1, 2, 3, 4` (dừng lại ngay trước `stop = 5`). Nếu muốn lấy cả số 5, bạn bắt buộc phải viết `range(1, 6)`.

> [!NOTE]
> **Cạm bẫy 3: Hiểu nhầm khối `else` trong vòng lặp**
> Trong vòng lặp, `else` mang ý nghĩa là: *"Nếu không bị ngắt giữa chừng bởi break thì chạy khối này"*. Nó hoàn toàn khác với `else` của câu lệnh `if`.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Đề bài:
1. Cho danh sách các số nguyên: `day_so = [12, 7, 19, 24, 35, 8, 42]`.
2. Hãy dùng vòng lặp `for` để:
   - In ra các số chẵn trong dãy.
   - Tính tổng của tất cả các số chẵn đó.
3. Dùng cấu trúc `for ... else` để tìm xem trong dãy có số nào chia hết cho 10 không:
   - Nếu có: In số đó ra và dừng vòng lặp bằng `break`.
   - Nếu không có: Khối `else` in ra thông báo: `"Không có số nào chia hết cho 10"`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
day_so = [12, 7, 19, 24, 35, 8, 42]

tong_chan = 0
print("--- INPUT ---")
print(f"Dãy số: {day_so}")

print("\n--- OUTPUT ---")
print("Các số chẵn trong dãy:")
for so in day_so:
    if so % 2 == 0:
        print(f"  * {so}")
        tong_chan += so

print(f"=> Tổng các số chẵn: {tong_chan}")

# Tìm số chia hết cho 10 với for ... else
for so in day_so:
    if so % 10 == 0:
        print(f"Tìm thấy số chia hết cho 10: {so}")
        break
else:
    print("Thông báo: Không có số nào trong dãy chia hết cho 10!")
```

**Output hiển thị:**
```text
--- INPUT ---
Dãy số: [12, 7, 19, 24, 35, 8, 42]

--- OUTPUT ---
Các số chẵn trong dãy:
  * 12
  * 24
  * 8
  * 42
=> Tổng các số chẵn: 86
Thông báo: Không có số nào trong dãy chia hết cho 10!
```
</details>

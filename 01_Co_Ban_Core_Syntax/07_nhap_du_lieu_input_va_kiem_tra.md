# 📥 BÀI 07: NHẬP DỮ LIỆU INPUT() VÀ KIỂM TRA TÍNH HỢP LỆ (VALIDATION)

> **Góc nhìn người học**: Bạn hãy tưởng tượng hàm `input()` giống như một **cánh cửa đón khách vào nhà**. Bạn không thể biết trước khách sẽ mang gì tới: họ có thể gõ đàng hoàng con số `25`, nhưng cũng có thể gõ nhầm chữ `"hai mươi lăm"`, hoặc thậm chí chỉ nhấn Enter để trống! Nếu ngôi nhà chương trình của bạn không có **người gác cổng kiểm tra giấy tờ** (Validation), cả hệ thống sẽ văng lỗi và đổ sụp ngay lập tức!

---

## 1. Khái Niệm Nhập Dữ Liệu & Tại Sao Cần Kiểm Tra Tính Hợp Lệ?

Trong mọi phần mềm tương tác với con người (ứng dụng CLI, form đăng ký, chat bot):
1. **Quy tắc vàng số 1 của hàm `input()`**: Hàm `input()` trong Python **luôn luôn trả về kiểu chuỗi (`str`)**, bất kể người dùng gõ vào số `100`, `3.14` hay chữ cái.
2. Nếu bạn muốn tính toán số học, bạn buộc phải **ép kiểu** (Type Casting) bằng `int()` hoặc `float()`.
3. Nhưng người dùng thì luôn khó lường! Nếu bạn viết `tuoi = int(input())` mà họ gõ chữ `"abc"`, chương trình sẽ bắn ra lỗi kinh điển `ValueError: invalid literal for int() with base 10: 'abc'` và dừng lại đột ngột.

Vì vậy, một lập trình viên chuyên nghiệp phải luôn áp dụng cơ chế: **Nhập ➔ Thử ép kiểu trong khối `try/except` ➔ Nếu sai thì thông báo nhẹ nhàng và yêu cầu nhập lại bằng vòng lặp `while True`** cho đến khi dữ liệu chuẩn xác mới tiếp tục!

---

## 2. Bảng Cú Pháp & Quy Trình Kiểm Tra Dữ Liệu Chuẩn Mực

| Cú pháp / Kỹ thuật | Mục đích sử dụng | Hành vi khi lỗi |
| :--- | :--- | :--- |
| `chuoi = input("Nhắc nhập: ")` | Tạm dừng chương trình chờ người dùng gõ phím và bấm Enter | Luôn trả về `str`, có thể là chuỗi rỗng `""` |
| `so = int(chuoi.strip())` | Ép chuỗi sang số nguyên | Bắn lỗi `ValueError` nếu chuỗi không phải chữ số |
| `thuc = float(chuoi.strip())` | Ép chuỗi sang số thực | Bắn lỗi `ValueError` nếu chuỗi chứa chữ hoặc định dạng sai |
| `try: ... except ValueError: ...` | Bẫy lỗi ép kiểu, ngăn chương trình bị sập | Nhảy sang khối `except` để xử lý êm đẹp |
| `while True: ... break` | Vòng lặp bất tận, chỉ thoát khi gặp `break` (khi dữ liệu đã hợp lệ) | Đảm bảo buộc người dùng phải nhập đúng mới cho qua |
| `min_val <= so <= max_val` | Kiểm tra số có nằm trong giới hạn cho phép | Trả về `True` hoặc `False` |
| `sdt.isdigit() and len(sdt) == 10` | Kiểm tra chuỗi toàn số và đủ 10 chữ số | Dùng cho kiểm tra nhanh số điện thoại |
| `re.match(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$", email)` | Kiểm tra định dạng hòm thư điện tử bằng Regex | Trả về `None` nếu sai định dạng |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi mẫu nằm trong tệp `07_nhap_du_lieu_input_va_kiem_tra.py`.

### 3.1. Bắt lỗi ValueError khi ép kiểu số
```python
du_lieu = "abc"
try:
    tuoi = int(du_lieu)
    print("Tuổi là:", tuoi)
except ValueError as e:
    print(f"Lỗi rồi: Không thể chuyển '{du_lieu}' thành số nguyên! Chi tiết: {e}")
```
**Output mô phỏng:**
```text
Lỗi rồi: Không thể chuyển 'abc' thành số nguyên! Chi tiết: invalid literal for int() with base 10: 'abc'
```

### 3.2. Mẫu vòng lặp chuẩn: "Bắt nhập lại tới khi đúng mới thôi"
```python
def nhap_so_nguyen_trong_khoang(loi_nhac: str, min_val: int, max_val: int) -> int:
    while True:
        tam = input(loi_nhac).strip()
        try:
            so = int(tam)
            if min_val <= so <= max_val:
                return so # Hợp lệ, trả về kết quả và thoát vòng lặp ngay
            print(f"  ⚠️ Số phải nằm trong khoảng từ {min_val} đến {max_val}!")
        except ValueError:
            print(f"  ⚠️ '{tam}' không phải là số nguyên hợp lệ, vui lòng nhập lại!")
```

### 3.3. Menu điều hướng CLI với `while True` và `break`
```python
while True:
    print("\n--- MENU HỆ THỐNG ---")
    print("1. Xem thông tin tài khoản")
    print("2. Đổi mật khẩu")
    print("0. Đăng xuất")
    chon = input("👉 Lựa chọn của bạn: ").strip()

    if chon == "1":
        print("  Họ tên: Nguyễn Văn An - Số dư: 1,000,000 VND")
    elif chon == "2":
        print("  Đã gửi mã OTP xác nhận về điện thoại...")
    elif chon == "0":
        print("  Tạm biệt và hẹn gặp lại!")
        break  # Thoát khỏi vòng lặp vô tận
    else:
        print("  ❌ Lựa chọn không hợp lệ, vui lòng chọn 1, 2 hoặc 0!")
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Dùng `int("3.7")` trực tiếp bị văng lỗi
```python
# SAI LẦM:
so = int("3.7") # ValueError: invalid literal for int() with base 10: '3.7'
# Vì "3.7" là chuỗi chứa dấu chấm thập phân, int() chỉ nhận chuỗi toàn chữ số!

# CÁCH SỬA ĐÚNG: Ép sang float trước rồi mới ép sang int (hoặc giữ nguyên float)
so_thuc = float("3.7")       # 3.7
so_nguyen = int(float("3.7")) # 3
```

### ⚠️ Bẫy 2: Không dọn khoảng trắng bằng `.strip()` trước khi ép kiểu
Người dùng dùng điện thoại rất hay bị bàn phím tự chèn khoảng trắng ở cuối: `"25 "`. May mắn là `int("25 ")` vẫn chạy được, nhưng nếu kiểm tra độ dài chuỗi hoặc chuỗi rỗng:
```python
chuoi = "   "
if chuoi == "": # Trả về False vì có 3 dấu cách!
    pass

# CÁCH SỬA ĐÚNG: Luôn strip() trước
if not chuoi.strip(): # Trả về True nếu chỉ toàn khoảng trắng hoặc rỗng
    print("Bạn chưa nhập gì cả!")
```

### ⚠️ Bẫy 3: Bẫy ngoại lệ quá rộng `except:` không chỉ rõ loại lỗi
```python
# CỰC KỲ KHÔNG NÊN:
try:
    x = int(input())
except: # Bắt sạch mọi lỗi, kể cả KeyboardInterrupt (Ctrl+C để dừng chương trình)
    print("Có lỗi gì đó...")

# NÊN DÙNG: Chỉ định danh đúng loại lỗi dự kiến
except ValueError:
    print("Vui lòng chỉ nhập các chữ số!")
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Hàm nhập điểm thi từ 0.0 đến 10.0
Viết một hàm `nhap_diem_thi()` liên tục nhắc người dùng nhập điểm số thực (cho phép số thập phân như `8.5`, `9.25`). Nếu người dùng nhập chữ, để trống hoặc nhập điểm nhỏ hơn `0` hay lớn hơn `10`, in thông báo nhắc nhở và yêu cầu nhập lại.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def nhap_diem_thi() -> float:
    while True:
        chuoi = input("Nhập điểm thi (0.0 - 10.0): ").strip()
        try:
            diem = float(chuoi)
            if 0.0 <= diem <= 10.0:
                return diem
            print("  ⚠️ Điểm thi phải nằm trong thang điểm từ 0.0 đến 10.0!")
        except ValueError:
            print(f"  ⚠️ '{chuoi}' không phải là điểm số hợp lệ, mời nhập lại!")

# Test thử:
diem_chuan = nhap_diem_thi()
print(f"✅ Điểm bạn đã nhập thành công: {diem_chuan}")
```
</details>

---

### 📝 Bài tập 2: Xác thực số điện thoại di động Việt Nam
Viết hàm `kiem_tra_sdt_vn(sdt: str) -> bool` trả về `True` nếu số điện thoại thỏa mãn cả 3 điều kiện:
1. Bắt đầu bằng chữ số `'0'`
2. Có tổng cộng đúng 10 chữ số
3. Tất cả các ký tự đều là số (`isdigit()`)

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
def kiem_tra_sdt_vn(sdt: str) -> bool:
    sdt = sdt.strip()
    # Kiểm tra đủ 10 ký tự, toàn bộ là chữ số và ký tự đầu là '0'
    return len(sdt) == 10 and sdt.isdigit() and sdt.startswith('0')

# Thử nghiệm:
print(kiem_tra_sdt_vn("0912345678"))  # True
print(kiem_tra_sdt_vn("912345678"))   # False (thiếu số 0 đầu)
print(kiem_tra_sdt_vn("091234567a"))  # False (chứa chữ cái)
```
</details>

---

### 📝 Bài tập 3: Mô phỏng ATM rút tiền
Viết chương trình nhập số tiền cần rút từ ATM. Điều kiện:
- Số tiền phải là số nguyên dương.
- Số tiền phải là **bội số của 50,000 VND** (vì cây ATM chỉ có tiền mệnh giá từ 50k trở lên).
- Số tiền tối đa cho 1 lần rút là 5,000,000 VND.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
def rut_tien_atm():
    so_du = 10_000_000 # Giả lập tài khoản có 10 triệu
    while True:
        raw = input("Nhập số tiền muốn rút (bội số 50k, tối đa 5 triệu): ").strip()
        try:
            tien = int(raw)
            if tien <= 0:
                print("  ⚠️ Số tiền rút phải lớn hơn 0!")
            elif tien > 5_000_000:
                print("  ⚠️ Tối đa mỗi lần chỉ được rút 5,000,000 VND!")
            elif tien % 50_000 != 0:
                print("  ⚠️ Số tiền phải là bội số của 50,000 VND (50k, 100k, 150k...)!")
            elif tien > so_du:
                print("  ⚠️ Số dư tài khoản không đủ để thực hiện giao dịch!")
            else:
                so_du -= tien
                print(f"🎉 Rút thành công {tien:,} VND! Số dư còn lại: {so_du:,} VND.")
                break
        except ValueError:
            print("  ⚠️ Vui lòng chỉ nhập số tiền bằng chữ số!")

# rut_tien_atm()
```
</details>


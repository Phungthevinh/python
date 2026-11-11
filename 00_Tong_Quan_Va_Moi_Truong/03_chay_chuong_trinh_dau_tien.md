# 🚀 BÀI 03: CHẠY CHƯƠNG TRÌNH ĐẦU TIÊN VÀ CƠ CHẾ INPUT / OUTPUT

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Lại Cần Nó?

### Ẩn dụ đời thực: Chiếc hộp phiên dịch thông minh
Khi mới học lập trình, bạn có thể hình dung máy tính giống như một **người phụ tá cần mẫn nhưng chỉ hiểu tín hiệu điện nhị phân 0 và 1**:
- **Chương trình máy tính (Source Code)**: Là danh sách các câu lệnh bằng tiếng Anh đơn giản mà bạn viết trong tệp tin có đuôi `.py`.
- **Thông dịch viên Python (Python Interpreter)**: Đóng vai trò cầu nối, đọc mã nguồn của bạn, dịch sang dạng mã trung gian (Bytecode) và chuyển vào máy ảo Python Virtual Machine (PVM) để máy tính thực thi.
- **Input (Đầu vào)**: Dữ liệu bạn cung cấp cho chương trình (gõ từ bàn phím, đọc từ tệp tin).
- **Output (Đầu ra)**: Kết quả chương trình trả lại cho bạn (in chữ lên màn hình, ghi vào tệp, gửi dữ liệu đi).

---

## 🛠️ 2. Các Lệnh & Cú Pháp Cơ Bản Nhất: `print()`, `input()` Và Chú Thích (Comments)

### 2.1. Lệnh in ra màn hình: `print()`
Lệnh `print()` hiển thị thông tin ra ngoài màn hình terminal:
```python
print("Xin chào thế giới!")
print(2026)
```

#### Tùy biến phân cách (`sep`) và ký tự kết thúc (`end`):
Mặc định `print()` phân cách các giá trị bằng dấu cách và tự động xuống dòng ở cuối:
```python
# sep: Ký tự ngăn cách giữa các giá trị (mặc định là " ")
print("2026", "11", "11", sep="-")  # In ra: 2026-11-11

# end: Ký tự in ở cuối dòng (mặc định là "\n" - xuống dòng)
print("Đang tải dữ liệu...", end="") # Không xuống dòng!
print(" Hoàn tất 100%!")            # Nối tiếp vào dòng trên
```

### 2.2. Nhập dữ liệu từ bàn phím: `input()`
Lệnh `input()` sẽ dừng chương trình lại, đợi người dùng gõ nội dung từ bàn phím rồi nhấn phím **Enter**.
> [!IMPORTANT]
> **Quy tắc vàng:** Giá trị trả về từ hàm `input()` **LUÔN LUÔN là một chuỗi ký tự (`str`)**, kể cả khi bạn nhập con số `100`!
```python
ten = input("Nhập tên của bạn: ")
print(f"Chào bạn {ten}!")
```

### 2.3. Chú thích trong mã nguồn (Comments)
Chú thích là những dòng chữ giúp con người đọc hiểu mã nguồn, trình thông dịch Python sẽ **bỏ qua hoàn toàn** không thực thi:
```python
# Đây là chú thích 1 dòng (bắt đầu bằng dấu thăng #)

"""
Đây là chuỗi tài liệu (Docstring) hoặc chú thích nhiều dòng,
thường được đặt ở đầu tệp tin hoặc đầu hàm để giải thích chi tiết.
"""
```

---

## 📥📤 3. Ví Dụ Thực Tế Minh Họa Đầy Đủ

Dưới đây là một chương trình hoàn chỉnh tính tuổi dựa trên năm sinh.

```python
# File: 03_chay_chuong_trinh_dau_tien.py
import datetime

# --- BƯỚC 1: LẤY DỮ LIỆU ĐẦU VÀO (INPUT) ---
ho_ten = "Lê Bảo Ngọc"
nam_sinh = 2003

print("--- INPUT (DỮ LIỆU ĐẦU VÀO) ---")
print(f"Họ tên  : {ho_ten}")
print(f"Năm sinh: {nam_sinh}")

# --- BƯỚC 2: MÁY TÍNH XỬ LÝ DỮ LIỆU (PROCESSING) ---
nam_hien_tai = datetime.datetime.now().year
tuoi = nam_hien_tai - nam_sinh

# --- BƯỚC 3: XUẤT KẾT QUẢ RA MÀN HÌNH (OUTPUT) ---
print("\n--- OUTPUT (KẾT QUẢ ĐẦU RA) ---")
print(f"Chào mừng {ho_ten}!")
print(f"Năm nay bạn {tuoi} tuổi.")

# Minh họa sep và end
print("Mã định danh học viên: ", end="")
print("HV", "2026", "03", sep="_")
```

### Kết quả hiển thị trên màn hình:
```text
--- INPUT (DỮ LIỆU ĐẦU VÀO) ---
Họ tên  : Lê Bảo Ngọc
Năm sinh: 2003

--- OUTPUT (KẾT QUẢ ĐẦU RA) ---
Chào mừng Lê Bảo Ngọc!
Năm nay bạn 23 tuổi.
Mã định danh học viên: HV_2026_03
```

---

## ⚠️ 4. Cạm Bẫy Người Mới Hay Gặp Nhất

> [!WARNING]
> **Cạm bẫy 1: Quên rằng `input()` luôn trả về dạng Chữ (Chuỗi - String)**
> Nếu bạn viết:
> ```python
> nam_sinh = input("Nhập năm sinh: ")  # Người dùng gõ: 2000
> tuoi = 2026 - nam_sinh              # ❌ LỖI: TypeError: unsupported operand type(s) for -: 'int' and 'str'!
> ```
> Máy tính sẽ báo lỗi vì không thể lấy số `2026` trừ đi một dòng chữ `"2000"`.  
> **Cách sửa đúng:** Ép kiểu sang số nguyên bằng lệnh `int()`:
> ```python
> nam_sinh = int(input("Nhập năm sinh: "))  # ✅ Đúng
> tuoi = 2026 - nam_sinh
> ```

> [!NOTE]
> **Cạm bẫy 2: Phân biệt chữ hoa chữ thường (Case Sensitivity)**
> Python phân biệt cực kỳ rạch ròi giữa chữ hoa và chữ thường: `Print()` hay `PRINT()` là **sai**, chỉ có `print()` toàn bộ chữ thường là đúng. Tương tự, tên biến `tuoi` và `Tuoi` là 2 biến hoàn toàn khác nhau.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Đề bài:
Hãy viết một chương trình nhận vào 2 biến:
- `chieu_dai = 10`
- `chieu_rong = 5`

Yêu cầu:
1. Tính chu vi và diện tích của hình chữ nhật.
2. In ra màn hình kết quả theo định dạng:
   - Dòng 1: In chu vi bằng lệnh `print()`.
   - Dòng 2: In diện tích bằng lệnh `print()` có tham số `sep=" = "` để nối tên và kết quả.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
chieu_dai = 10
chieu_rong = 5

chu_vi = (chieu_dai + chieu_rong) * 2
dien_tich = chieu_dai * chieu_rong

print("--- INPUT ---")
print(f"Chiều dài = {chieu_dai}, Chiều rộng = {chieu_rong}")

print("\n--- OUTPUT ---")
print(f"Chu vi hình chữ nhật  : {chu_vi}")
print("Diện tích hình chữ nhật", dien_tich, sep=" = ")
```

**Output hiển thị:**
```text
--- INPUT ---
Chiều dài = 10, Chiều rộng = 5

--- OUTPUT ---
Chu vi hình chữ nhật  : 30
Diện tích hình chữ nhật = 50
```
</details>

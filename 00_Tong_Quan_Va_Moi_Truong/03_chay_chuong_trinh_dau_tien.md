# 🚀 BÀI 03: CHẠY CHƯƠNG TRÌNH ĐẦU TIÊN VÀ CƠ CHẾ INPUT / OUTPUT

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Lại Cần Nó?

Khi mới học lập trình, bạn có thể hình dung máy tính giống như một **người giúp việc cực kỳ chăm chỉ nhưng chỉ làm chính xác những gì bạn bảo**. 
- **Chương trình máy tính (Code)**: Là một danh sách các câu lệnh bằng tiếng Anh đơn giản mà bạn viết ra để hướng dẫn máy tính.
- **Python**: Là người thông dịch (phiên dịch viên). Python sẽ đọc từng dòng lệnh của bạn và chuyển thành ngôn ngữ máy (0 và 1) để máy tính thực thi.
- **Input (Đầu vào)**: Dữ liệu bạn cung cấp cho máy tính (ví dụ: gõ tên bạn từ bàn phím, tải 1 file ảnh).
- **Output (Đầu ra)**: Kết quả máy tính trả lại cho bạn (ví dụ: hiển thị dòng chữ lên màn hình, in ra kết quả phép tính).

---

## 🛠️ 2. Lệnh Cơ Bản Nhất: `print()` và `input()`

### 2.1. Lệnh in ra màn hình: `print()`
Lệnh `print()` dùng để hiển thị thông tin ra ngoài màn hình terminal.
```python
print("Xin chào thế giới!")
print(2026)
```

### 2.2. Nhập dữ liệu từ bàn phím: `input()`
Lệnh `input()` sẽ dừng chương trình lại, đợi người dùng gõ gì đó từ bàn phím rồi nhấn phím **Enter**.
```python
ten = input("Nhập tên của bạn: ")
print(f"Chào bạn {ten}!")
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
```

### Kết quả hiển thị trên màn hình:
```text
--- INPUT (DỮ LIỆU ĐẦU VÀO) ---
Họ tên  : Lê Bảo Ngọc
Năm sinh: 2003

--- OUTPUT (KẾT QUẢ ĐẦU RA) ---
Chào mừng Lê Bảo Ngọc!
Năm nay bạn 23 tuổi.
```

---

## ⚠️ 4. Cạm Bẫy Người Mới Hay Gặp Nhất

> [!WARNING]
> **Cạm bẫy 1: Quên rằng `input()` luôn trả về dạng Chữ (Chuỗi - String)**
> Nếu bạn viết:
> ```python
> nam_sinh = input("Nhập năm sinh: ")  # Nhập 2000
> tuoi = 2026 - nam_sinh              # ❌ LỖI: TypeError!
> ```
> Máy tính sẽ báo lỗi vì không thể lấy số `2026` trừ đi một dòng chữ `"2000"`.  
> **Cách sửa đúng:** Ép kiểu sang số nguyên bằng lệnh `int()`:
> ```python
> nam_sinh = int(input("Nhập năm sinh: "))  # ✅ Đúng
> tuoi = 2026 - nam_sinh
> ```

> [!NOTE]
> **Cạm bẫy 2: Phân biệt chữ hoa chữ thường**
> Python phân biệt cực kỳ rạch ròi: `Print()` hay `PRINT()` là **sai**, chỉ có `print()` chữ thường là đúng.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

**Đề bài:** Hãy viết một chương trình nhỏ nhận vào:
- Chiều dài hình chữ nhật = `10`
- Chiều rộng hình chữ nhật = `5`

Và in ra kết quả:
- Chu vi hình chữ nhật
- Diện tích hình chữ nhật

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
chieu_dai = 10
chieu_rong = 5

chu_vi = (chieu_dai + chieu_rong) * 2
dien_tich = chieu_dai * chieu_rong

print("--- INPUT ---")
print(f"Chiều dài = {chieu_dai}, Chiều rộng = {chieu_rong}")

print("--- OUTPUT ---")
print(f"Chu vi hình chữ nhật  : {chu_vi}")
print(f"Diện tích hình chữ nhật: {dien_tich}")
```
</details>


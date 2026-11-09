# 📘 BÀI 01: XỬ LÝ NGOẠI LỆ (EXCEPTION) - TÚI KHÍ AN TOÀN TRONG CODE

---

## 💡 1. Ngoại Lệ (Exception) Là Gì?

Hãy tưởng tượng bạn đang lái xe ô tô:
- Khi có sự cố bất ngờ va chạm, xe sẽ bung **Túi khí an toàn (Airbag)** để bảo vệ tính mạng bạn.
- Trong lập trình, khi có sự cố xảy ra (ví dụ: người dùng nhập chữ vào ô tính tuổi, mạng bị đứt, file không tìm thấy), nếu bạn không xử lý, chương trình sẽ **bị sập (Crash)** ngay lập tức và hiện lên một đống chữ đỏ đáng sợ (`Traceback`).
- **Xử lý ngoại lệ (`try - except`)** chính là túi khí an toàn giúp ứng dụng của bạn bắt lấy lỗi, hiển thị thông báo nhẹ nhàng cho người dùng và tiếp tục chạy bình thường!

---

## 🛡️ 2. Chu Trình 4 Bước Hoàn Hảo: `try - except - else - finally`

```text
try:
    # 1. Thử làm một việc có thể gây ra nguy cơ lỗi
except TênLỗi:
    # 2. Nếu có lỗi xảy ra -> Chạy khối này để giải cứu
else:
    # 3. Nếu KHÔNG có lỗi nào xảy ra -> Chạy khối này
finally:
    # 4. Dù thành công hay thất bại -> Khối này LUÔN LUÔN được chạy (ví dụ đóng file)
```

### Ví dụ đơn giản:
```python
try:
    so = int(input("Nhập một số: "))
    ket_qua = 100 / so
except ValueError:
    print("Bạn phải nhập số, không được nhập chữ!")
except ZeroDivisionError:
    print("Không thể chia cho số 0!")
else:
    print(f"100 chia cho {so} = {ket_qua}")
finally:
    print("Cảm ơn bạn đã sử dụng chương trình!")
```

---

## 🌟 3. Tính Năng Mới: `ExceptionGroup` và `except*` (PEP 654)

Trong các ứng dụng hiện đại chạy đa nhiệm, nhiều lỗi có thể nổ ra cùng một lúc. Python cung cấp cú pháp `except*` (có dấu sao) để bóc tách riêng từng nhóm lỗi một cách cực kỳ thông minh mà không bỏ sót bất kỳ lỗi nào.

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_xu_ly_ngoai_le_exception_groups.py

def chia_tien_an_an_toan(tong_tien: float, so_nguoi: int) -> str:
    try:
        tien_moi_nguoi = tong_tien / so_nguoi
    except ZeroDivisionError:
        return "Lỗi: Số người tham gia phải lớn hơn 0!"
    except TypeError:
        return "Lỗi: Số tiền hoặc số người phải là số, không thể là dạng chữ!"
    else:
        return f"Mỗi người cần đóng: {tien_moi_nguoi:,.0f} VND"


# --- INPUT ---
test_cases = [
    (1_200_000.0, 4),   # Hợp lệ
    (500_000.0, 0),     # Lỗi chia cho 0
]

print("--- INPUT ---: Kiểm thử các trường hợp dữ liệu")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
for tien, nguoi in test_cases:
    thong_bao = chia_tien_an_an_toan(tien, nguoi)
    print(f"  * Tổng tiền {tien:,.0f} đ cho {nguoi} người -> {thong_bao}")
```

### Kết quả in ra màn hình:
```text
--- INPUT ---: Kiểm thử các trường hợp dữ liệu

--- OUTPUT ---:
  * Tổng tiền 1,200,000 đ cho 4 người -> Mỗi người cần đóng: 300,000 VND
  * Tổng tiền 500,000 đ cho 0 người -> Lỗi: Số người tham gia phải lớn hơn 0!
```


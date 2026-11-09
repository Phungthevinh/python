# 📘 BÀI 01: BẢO MẬT ỨNG DỤNG - MẬT MÃ HỌC VỚI SECRETS VÀ HASHLIB

---

## 💡 1. Tại Sao Tuyệt Đối Không Dùng Module `random` Cho Mật Khẩu?

Nhiều người mới học thường viết:
```python
import random
# ❌ RẤT NGUY HIỂM:
token = random.randint(100000, 999999) # Sinh mã OTP
```
**Tại sao lại nguy hiểm?**
- Module `random` trong Python sử dụng thuật toán giả ngẫu nhiên Mersenne Twister.
- Một hacker chỉ cần quan sát vài kết quả ngẫu nhiên là có thể **dự đoán chính xác 100% các số tiếp theo** sẽ sinh ra!
- **Quy tắc vàng:** Chỉ dùng `random` để chơi game, tung xúc xắc. Khi dính tới **mật khẩu, OTP, mã token thanh toán**, bạn **bắt buộc phải dùng module `secrets`** (tích hợp chuẩn mật mã an toàn cấp hệ điều hành)!

---

## 🔒 2. Băm Mật Khẩu 1 Chiều (Hashing) & Kỹ Thuật Thêm Muối (Salting)

> [!CAUTION]
> **Tuyệt đối không bao giờ lưu mật khẩu dưới dạng chữ thô (Plaintext)** vào cơ sở dữ liệu! Nếu máy chủ bị hacker xâm nhập, toàn bộ mật khẩu người dùng sẽ bị lộ!

**Cách các tập đoàn lớn bảo vệ mật khẩu:**
1. **Hàm băm 1 chiều (SHA-256)**: Biến chuỗi mật khẩu thành một dãy mã hóa 64 ký tự loằng ngoằng. Điều kỳ diệu là: Từ mật khẩu tạo ra mã băm thì mất 0.001 giây, nhưng **từ mã băm dịch ngược lại mật khẩu ban đầu là điều bất khả thi**!
2. **Thêm muối (Salt)**: Rắc thêm một chuỗi ngẫu nhiên bí mật vào mật khẩu trước khi băm, giúp vô hiệu hóa hoàn toàn bảng tra cứu mật khẩu có sẵn của hacker (Rainbow Table).

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_secrets_hashlib_va_ma_hoa.py
import secrets
import hashlib
import hmac

# 1. Sinh chuỗi ngẫu nhiên bảo mật cao (Token)
token_otp = secrets.token_hex(4) # Sinh 8 ký tự hex ngẫu nhiên

# 2. Băm mật khẩu kèm Salt
mat_khau_goc = "MatKhau123@"
muoi = secrets.token_hex(8)

ma_bam = hashlib.sha256((mat_khau_goc + muoi).encode()).hexdigest()

# --- INPUT ---
print("--- INPUT ---")
print(f"Mật khẩu người dùng đặt: '{mat_khau_goc}'")

# --- OUTPUT ---
print("\n--- OUTPUT ---")
print(f"Mã OTP bí mật sinh bằng secrets: {token_otp.upper()}")
print(f"Muối ngẫu nhiên (Salt)        : {muoi}")
print(f"Mã băm lưu vào cơ sở dữ liệu   : {ma_bam}")

# 3. So khớp an toàn chống tấn công Timing Attack
mat_khau_nguoi_dung_nhap = "MatKhau123@"
kiem_tra = hashlib.sha256((mat_khau_nguoi_dung_nhap + muoi).encode()).hexdigest()
dang_nhap_thanh_cong = hmac.compare_digest(ma_bam, kiem_tra)

print(f"Đăng nhập thành công: {dang_nhap_thanh_cong}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---
Mật khẩu người dùng đặt: 'MatKhau123@'

--- OUTPUT ---
Mã OTP bí mật sinh bằng secrets: 4E9B12AC
Muối ngẫu nhiên (Salt)        : 8f3a91bc7d0e4125
Mã băm lưu vào cơ sở dữ liệu   : a75b839f201e... (64 ký tự)
Đăng nhập thành công: True
```


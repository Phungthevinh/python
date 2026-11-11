# 📘 BÀI 01: BẢO MẬT ỨNG DỤNG - MẬT MÃ HỌC VỚI SECRETS VÀ HASHLIB

---

## 💡 1. Tại Sao Tuyệt Đối Không Dùng Module `random` Cho Mật Khẩu?

Nhiều người mới học thường viết code sinh mã xác thực OTP hay mật khẩu ngẫu nhiên như sau:
```python
import random
# ❌ CỰC KỲ NGUY HIỂM:
ma_otp = random.randint(100000, 999999)
```
**Tại sao lại nguy hiểm?**
- Module `random` trong Python sử dụng thuật toán giả ngẫu nhiên Mersenne Twister. Thuật toán này sinh số dựa trên một hạt giống (seed) toán học hoàn toàn có thể tính toán được.
- Một hacker chỉ cần quan sát khoảng vài chục số ngẫu nhiên do hàm `random` sinh ra là có thể **dự đoán chính xác 100% tất cả các số OTP hoặc mật khẩu tiếp theo**!

> 🧠 **Ẩn dụ đời thực:**
> - **Module `random`**: Giống như **viên xúc xắc của một nhà ảo thuật**: Nhìn bề ngoài thì tưởng ngẫu nhiên, nhưng ảo thuật gia đã cài sẵn quy luật bên trong và hoàn toàn biết trước mặt nào sẽ xuất hiện. Thích hợp để làm game, mô phỏng tung đồng xu, nhưng đưa cho ngân hàng dùng thì sẽ mất sạch tiền!
> - **Module `secrets`**: Giống như **chiếc máy quay xổ số lồng cầu của cơ quan khí tượng nhà nước**: Nó lấy tín hiệu ngẫu nhiên từ tiếng ồn phần cứng, nhiệt độ CPU, xung nhịp chuột của hệ điều hành. Không một ai trên thế giới có thể dự đoán được kết quả!

### Hàm băm 1 chiều (One-way Hash) & Kỹ thuật thêm muối (Salting)
- **Ẩn dụ chiếc máy xay sinh tố**: Bạn bỏ quả xoài, quả cam vào máy xay sinh tố trong 1 giây để tạo ra ly sinh tố. Nhưng từ ly sinh tố đó, **không một ai có thể tách ngược lại thành quả xoài và quả cam nguyên vẹn**! Đó chính là nguyên lý của hàm băm 1 chiều (SHA-256).
- **Thêm muối (Salt)**: Hacker thường lập sẵn một cuốn từ điển hàng triệu mật khẩu phổ biến kèm mã băm của chúng (gọi là Rainbow Table). Khi bạn "rắc thêm muối" (một chuỗi ngẫu nhiên bí mật cho riêng từng người dùng), cuốn từ điển của hacker sẽ trở nên hoàn toàn vô dụng!

---

## 🛠️ 2. Cú Pháp & Bảng So Sánh Kỹ Thuật

### 2.1. So sánh `random` vs `secrets`

| Tiêu chí | Module `random` | Module `secrets` |
| :--- | :--- | :--- |
| **Bản chất** | Giả ngẫu nhiên (Pseudo-random) | Ngẫu nhiên mật mã học an toàn (CSPRNG) |
| **Mục đích sử dụng** | Game, mô phỏng khoa học, chia bài Poker ảo | Mật khẩu, Token xác thực API, OTP, khóa mã hóa |
| **Khả năng dự đoán** | Có thể đoán trước nếu biết chuỗi đầu | Không thể đoán trước |

### 2.2. So sánh chuỗi an toàn chống Timing Attack
Khi bạn so sánh hai chuỗi bằng `hash1 == hash2`:
- Python sẽ so sánh từng ký tự từ trái qua phải. Nếu ký tự đầu tiên khác nhau, Python sẽ dừng lại và trả về `False` ngay lập tức (mất 1 nano-giây).
- Nếu chuỗi khớp được 10 ký tự đầu rồi mới sai, Python sẽ mất nhiều thời gian hơn một chút (10 nano-giây).
- Hacker dùng máy đo thời gian phản hồi cực nhạy để dò từng ký tự một!
- **Giải pháp:** Sử dụng **`hmac.compare_digest(a, b)`** luôn luôn so sánh toàn bộ độ dài chuỗi trong một khoảng thời gian hằng số cố định (Constant Time), triệt tiêu hoàn toàn lỗ hổng này!

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn triển khai hoàn chỉnh trong file [01_secrets_hashlib_va_ma_hoa.py](01_secrets_hashlib_va_ma_hoa.py):

```python
import hmac
import hashlib
import secrets

def sinh_token_bao_mat(so_byte: int = 32) -> str:
    return secrets.token_hex(so_byte)

def bam_mat_khau(mat_khau_tho: str) -> tuple[str, str]:
    muoi = secrets.token_hex(16)
    du_lieu_ket_hop = (mat_khau_tho + muoi).encode("utf-8")
    ma_bam = hashlib.sha256(du_lieu_ket_hop).hexdigest()
    return ma_bam, muoi

def xac_thuc_mat_khau(mat_khau_nhap: str, ma_bam_goc: str, muoi: str) -> bool:
    du_lieu_kiem_tra = (mat_khau_nhap + muoi).encode("utf-8")
    ma_bam_kiem_tra = hashlib.sha256(du_lieu_kiem_tra).hexdigest()
    return hmac.compare_digest(ma_bam_goc, ma_bam_kiem_tra)
```

### Chạy file thực thi:
```bash
python 12_Bao_Mat_Va_Cryptography/01_secrets_hashlib_va_ma_hoa.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 12_01: BẢO MẬT VÀ MÃ HÓA VỚI SECRETS VÀ HASHLIB
======================================================================

--- 1. SINH TOKEN XÁC THỰC AN TOÀN CAO VỚI SECRETS ---
--- OUTPUT ---: Token ngẫu nhiên (32 ký tự hex): e9a83d71f54c20b4a78103c80e1b689a

--- 2. BĂM MẬT KHẨU AN TOÀN 1 CHIỀU (SHA-256 + SALT) ---
--- INPUT ---: Mật khẩu gốc = 'MatKhauSieuKho123@#'
--- OUTPUT ---:
  * Chuỗi muối (Salt) ngẫu nhiên: 4f18d7cb12948ea92f8016ba38ce61d2
  * Mã băm SHA-256 lưu DB       : 64b8a21c... (64 ký tự hex)

--- 3. XÁC THỰC MẬT KHẨU VỚI HMAC.COMPARE_DIGEST ---
--- OUTPUT ---:
  * Thử nhập đúng mật khẩu: True (Đăng nhập thành công)
  * Thử nhập sai mật khẩu : False (Từ chối truy cập)

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Lưu mật khẩu dưới dạng văn bản thô (Plaintext)
Nếu lưu mật khẩu người dùng dạng `"123456"` vào tệp hay database, khi máy chủ bị tấn công hoặc file sao lưu bị lộ, hacker sẽ chiếm toàn bộ tài khoản người dùng! **Tuyệt đối luôn luôn băm mật khẩu trước khi lưu trữ.**

### ⚠️ Bẫy 2: Dùng các thuật toán băm đã bị phá vỡ (MD5, SHA-1)
Nhiều tài liệu cũ trên mạng vẫn hướng dẫn dùng `hashlib.md5()` hoặc `hashlib.sha1()`. Các thuật toán này hiện nay đã bị phá vỡ hoàn toàn và có thể bị giải mã trong vài giây bằng card đồ họa GPU! Tối thiểu phải dùng `SHA-256` hoặc thuật toán kéo dài khóa chuyên dụng (`PBKDF2`, `Argon2`, `Bcrypt`).

### ⚠️ Bẫy 3: Quên gọi `.encode("utf-8")` trước khi băm
Các hàm của `hashlib` chỉ nhận mảng byte (Bytes), không nhận trực tiếp chuỗi chữ `str`. Nếu viết `hashlib.sha256("mat_khau")`, Python sẽ báo lỗi `TypeError: Strings must be encoded before hashing`. Luôn gọi `.encode("utf-8")`.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Sinh mã OTP 6 chữ số ngẫu nhiên an toàn bằng `secrets`
Hãy viết hàm `sinh_ma_otp() -> str` trả về một chuỗi đúng 6 chữ số ngẫu nhiên (từ `"000000"` đến `"999999"`) sử dụng module `secrets`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import secrets

def sinh_ma_otp() -> str:
    # randbelow(1000000) sinh số từ 0 đến 999999
    # zfill(6) đảm bảo nếu ra số 5 thì chuỗi sẽ là "000005"
    so = secrets.randbelow(1_000_000)
    return str(so).zfill(6)

# Chạy thử:
otp = sinh_ma_otp()
print(f"Mã OTP gửi qua tin nhắn SMS: {otp}")
```
</details>

---

### 📌 Bài tập 2: Tăng cường bảo mật với thuật toán kéo dài khóa `PBKDF2_HMAC`
Trong thực tế doanh nghiệp, các chuyên gia bảo mật khuyến nghị lặp lại hàm băm hàng chục ngàn lần để làm chậm quá trình bẻ khóa của hacker (Key Stretching). Hãy viết hàm băm mật khẩu bằng `hashlib.pbkdf2_hmac` với 100,000 vòng lặp.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import hashlib
import secrets

def bam_pbkdf2(mat_khau: str) -> tuple[str, str]:
    muoi = secrets.token_bytes(16)
    khoa = hashlib.pbkdf2_hmac(
        hash_name="sha256",
        password=mat_khau.encode("utf-8"),
        salt=muoi,
        iterations=100_000  # Lặp 100,000 lần
    )
    return khoa.hex(), muoi.hex()

# Chạy thử:
ma_bam, muoi = bam_pbkdf2("MatKhauDoanhNghiep2026@")
print(f"Mã băm PBKDF2 siêu an toàn: {ma_bam}")
```
</details>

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

### Phân biệt Băm (Hashing), Ký xác thực (HMAC) & Mã hóa (Encryption)
- **Băm 1 chiều (Hashing - chiếc máy xay sinh tố)**: Biến dữ liệu thành chuỗi cố định và **không thể đảo ngược**.
  - **Hàm băm nhanh (`hashlib.sha256`)**: Dùng để kiểm tra toàn vẹn file (checksum), chữ ký số — **TUYỆT ĐỐI KHÔNG dùng trực tiếp để băm mật khẩu** vì GPU hiện đại tính hàng tỷ hash/giây!
  - **Hàm băm mật khẩu chuyên dụng (KDF chậm & tốn RAM + Salt)**: Bắt buộc dùng **`Argon2id`** (chuẩn khuyến nghị số 1 của OWASP, cài qua `argon2-cffi` / `pwdlib`), **`hashlib.scrypt`** (tích hợp sẵn trong thư viện chuẩn Python), hoặc **`hashlib.pbkdf2_hmac`** (tối thiểu 600,000 vòng với SHA-256).
- **Ký xác thực thông điệp (`hmac`)**: Dùng khóa bí mật chung + SHA-256 để chứng minh dữ liệu (ví dụ webhook thanh toán) không bị chỉnh sửa trên đường truyền.
- **Mã hóa 2 chiều (Encryption)**: Có thể giải mã ngược lại bằng khóa bí mật (khi cần đọc lại dữ liệu như số thẻ/token bên thứ ba — dùng thư viện chuẩn ngành `cryptography.fernet`, không tự chế thuật toán mã hóa).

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
import hashlib
import hmac
import secrets

def sinh_token_bao_mat(so_byte: int = 32) -> str:
    return secrets.token_hex(so_byte)

def bam_mat_khau_scrypt(mat_khau_tho: str) -> tuple[str, str]:
    muoi = secrets.token_bytes(16)
    # scrypt là hàm KDF tốn RAM có sẵn trong stdlib (Production OWASP: n=2**17 hoặc dùng Argon2id)
    ma_bam = hashlib.scrypt(mat_khau_tho.encode("utf-8"), salt=muoi, n=2**14, r=8, p=1, dklen=32)
    return ma_bam.hex(), muoi.hex()

def xac_thuc_mat_khau_scrypt(mat_khau_nhap: str, ma_bam_goc_hex: str, muoi_hex: str) -> bool:
    muoi = bytes.fromhex(muoi_hex)
    ma_bam_kiem_tra = hashlib.scrypt(mat_khau_nhap.encode("utf-8"), salt=muoi, n=2**14, r=8, p=1, dklen=32)
    return hmac.compare_digest(bytes.fromhex(ma_bam_goc_hex), ma_bam_kiem_tra)

def ky_va_xac_thuc_hmac(khoa_bi_mat: bytes, thong_diep: bytes) -> tuple[str, bool]:
    chu_ky = hmac.new(khoa_bi_mat, thong_diep, hashlib.sha256).hexdigest()
    chu_ky_kiem_tra = hmac.new(khoa_bi_mat, thong_diep, hashlib.sha256).hexdigest()
    return chu_ky, hmac.compare_digest(chu_ky, chu_ky_kiem_tra)
```

### Chạy file thực thi:
```bash
python 12_Bao_Mat_Va_Cryptography/01_secrets_hashlib_va_ma_hoa.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 12_01: BẢO MẬT VÀ MẬT MÃ HỌC VỚI SECRETS, HASHLIB & HMAC
======================================================================

--- 1. SINH TOKEN XÁC THỰC AN TOÀN CAO VỚI SECRETS ---
--- OUTPUT ---: Token ngẫu nhiên (32 ký tự hex): e9a83d71f54c20b4a78103c80e1b689a

--- 2. BĂM MẬT KHẨU AN TOÀN VỚI HASHLIB.SCRYPT + SALT ---
--- INPUT ---: Mật khẩu gốc = 'MatKhauSieuKho123@#'
--- OUTPUT ---:
  * Chuỗi muối (Salt) ngẫu nhiên: 4f18d7cb12948ea92f8016ba38ce61d2
  * Mã băm scrypt lưu DB        : 64b8a21c... (64 ký tự hex)

--- 3. XÁC THỰC MẬT KHẨU VỚI HMAC.COMPARE_DIGEST ---
--- OUTPUT ---:
  * Thử nhập đúng mật khẩu: True (Đăng nhập thành công)
  * Thử nhập sai mật khẩu : False (Từ chối truy cập)

--- 4. SHA-256 CHECKSUM & KÝ XÁC THỰC THÔNG ĐIỆP BẰNG HMAC ---
  * SHA-256 checksum dữ liệu : ...
  * Chữ ký HMAC-SHA256       : ... (Hợp lệ: True)

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Lưu mật khẩu dưới dạng văn bản thô (Plaintext)
Nếu lưu mật khẩu người dùng dạng `"123456"` vào tệp hay database, khi máy chủ bị tấn công hoặc file sao lưu bị lộ, hacker sẽ chiếm toàn bộ tài khoản người dùng! **Tuyệt đối luôn luôn băm mật khẩu trước khi lưu trữ.**

### ⚠️ Bẫy 2: Dùng hàm băm nhanh (`MD5`, `SHA-1`, hay kể cả `SHA-256`) cho mật khẩu
Nhiều tài liệu cũ hướng dẫn dùng `hashlib.md5()`, `sha1()` hoặc `sha256(password + salt)` để băm mật khẩu. `MD5`/`SHA-1` đã bị phá vỡ, còn **`SHA-256` quá nhanh** nên dàn GPU hiện đại có thể dò hàng tỷ mật khẩu mỗi giây!  
**Chuẩn bảo mật hiện đại (OWASP):**
- **Mật khẩu:** Bắt buộc dùng **`Argon2id`** (`argon2-cffi` / `pwdlib`), **`hashlib.scrypt`** (có sẵn trong stdlib), hoặc **`hashlib.pbkdf2_hmac`** (≥ 600,000 vòng SHA-256).
- **`SHA-256`:** Chỉ dùng cho kiểm tra toàn vẹn tệp tin (file checksum), chữ ký số, HMAC.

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
Theo khuyến nghị OWASP hiện hành cho PBKDF2-HMAC-SHA256, số vòng lặp tối thiểu nên đạt **600,000 vòng** để làm chậm quá trình bẻ khóa của hacker (Key Stretching). Hãy viết hàm băm mật khẩu bằng `hashlib.pbkdf2_hmac` với 600,000 vòng lặp.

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
        iterations=600_000  # Chuẩn OWASP >= 600,000 vòng cho SHA-256
    )
    return khoa.hex(), muoi.hex()

# Chạy thử:
ma_bam, muoi = bam_pbkdf2("MatKhauDoanhNghiep2026@")
print(f"Mã băm PBKDF2 siêu an toàn: {ma_bam}")
```
</details>

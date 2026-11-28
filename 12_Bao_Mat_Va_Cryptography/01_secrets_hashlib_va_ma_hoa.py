"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 12_Bao_Mat_Va_Cryptography
Bài học: 01_secrets_hashlib_va_ma_hoa.py
Tags: #security #cryptography #secrets #hashlib #scrypt #sha256 #timing_attack #hmac
Cấp độ: Nâng cao đến Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt `random` (giả ngẫu nhiên) và `secrets` (ngẫu nhiên bảo mật mật mã học CSPRNG).
2. Băm mật khẩu chuẩn bảo mật bằng KDF tốn RAM (`hashlib.scrypt` tích hợp sẵn; thực tế ưu tiên `Argon2id`).
3. Dùng `hashlib.sha256` đúng mục đích (kiểm tra toàn vẹn dữ liệu/checksum) và `hmac` để ký xác thực thông điệp.
4. Phòng chống tấn công phân tích thời gian (Timing Attacks) với `hmac.compare_digest()`.
"""

import hashlib
import hmac
import secrets


def sinh_token_bao_mat(so_byte: int = 32) -> str:
    """Sinh token ngẫu nhiên bảo mật cao dùng làm mã xác thực API hoặc Reset Password."""
    # secrets sử dụng bộ sinh ngẫu nhiên an toàn của hệ điều hành (CSPRNG)
    return secrets.token_hex(so_byte)


def bam_mat_khau_scrypt(mat_khau_tho: str) -> tuple[str, str]:
    """
    Băm mật khẩu bằng `hashlib.scrypt` (thuật toán KDF chậm & tốn RAM - Memory-Hard).
    KHÔNG dùng hashlib.sha256() đơn thuần để băm mật khẩu vì GPU bẻ khóa cực nhanh!
    Lưu ý: Demo dùng n=2**14 để chạy nhanh; trên Production theo OWASP nên dùng
    Argon2id (argon2-cffi / pwdlib) hoặc scrypt với n=2**17, r=8, p=1.
    """
    muoi = secrets.token_bytes(16)
    ma_bam = hashlib.scrypt(
        mat_khau_tho.encode("utf-8"),
        salt=muoi,
        n=2**14,
        r=8,
        p=1,
        dklen=32,
    )
    return ma_bam.hex(), muoi.hex()


def xac_thuc_mat_khau_scrypt(mat_khau_nhap: str, ma_bam_goc_hex: str, muoi_hex: str) -> bool:
    """
    Xác thực mật khẩu người dùng gõ vào bằng scrypt + hmac.compare_digest()
    để so sánh trong thời gian hằng số (Constant Time), chống Timing Attack.
    """
    muoi = bytes.fromhex(muoi_hex)
    ma_bam_kiem_tra = hashlib.scrypt(
        mat_khau_nhap.encode("utf-8"),
        salt=muoi,
        n=2**14,
        r=8,
        p=1,
        dklen=32,
    )
    return hmac.compare_digest(bytes.fromhex(ma_bam_goc_hex), ma_bam_kiem_tra)


def ky_va_xac_thuc_hmac(khoa_bi_mat: bytes, thong_diep: bytes) -> tuple[str, bool]:
    """Dùng HMAC-SHA256 để ký xác thực tính toàn vẹn và nguồn gốc của webhook/payload."""
    chu_ky = hmac.new(khoa_bi_mat, thong_diep, hashlib.sha256).hexdigest()
    chu_ky_kiem_tra = hmac.new(khoa_bi_mat, thong_diep, hashlib.sha256).hexdigest()
    return chu_ky, hmac.compare_digest(chu_ky, chu_ky_kiem_tra)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 12_01: BẢO MẬT VÀ MẬT MÃ HỌC VỚI SECRETS, HASHLIB & HMAC")
    print("=" * 70)

    # 1. Sinh Token
    print("\n--- 1. SINH TOKEN XÁC THỰC AN TOÀN CAO VỚI SECRETS ---")
    token = sinh_token_bao_mat(16)
    print(f"--- OUTPUT ---: Token ngẫu nhiên (32 ký tự hex): {token}")

    # 2. Băm mật khẩu chuẩn bảo mật với scrypt + Salt
    print("\n--- 2. BĂM MẬT KHẨU AN TOÀN VỚI HASHLIB.SCRYPT + SALT ---")
    password_goc = "MatKhauSieuKho123@#"
    print(f"--- INPUT ---: Mật khẩu gốc = '{password_goc}'")

    ma_bam, muoi = bam_mat_khau_scrypt(password_goc)
    print("--- OUTPUT ---:")
    print(f"  * Chuỗi muối (Salt) ngẫu nhiên: {muoi}")
    print(f"  * Mã băm scrypt lưu DB        : {ma_bam}")

    # 3. So khớp an toàn chống Timing Attack
    print("\n--- 3. XÁC THỰC MẬT KHẨU VỚI HMAC.COMPARE_DIGEST ---")
    dung = xac_thuc_mat_khau_scrypt("MatKhauSieuKho123@#", ma_bam, muoi)
    sai = xac_thuc_mat_khau_scrypt("MatKhauSai", ma_bam, muoi)

    print("--- OUTPUT ---:")
    print(f"  * Thử nhập đúng mật khẩu: {dung} (Đăng nhập thành công)")
    print(f"  * Thử nhập sai mật khẩu : {sai} (Từ chối truy cập)")

    # 4. Dùng SHA-256 đúng mục đích (Checksum) & HMAC ký xác thực thông điệp
    print("\n--- 4. SHA-256 CHECKSUM & KÝ XÁC THỰC THÔNG ĐIỆP BẰNG HMAC ---")
    du_lieu = b'{"order_id": 101, "amount": 500000}'
    checksum = hashlib.sha256(du_lieu).hexdigest()
    chu_ky, hop_le = ky_va_xac_thuc_hmac(b"khoa_webhook_bi_mat", du_lieu)
    print(f"  * SHA-256 checksum dữ liệu : {checksum[:32]}...")
    print(f"  * Chữ ký HMAC-SHA256       : {chu_ky[:32]}... (Hợp lệ: {hop_le})")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 12_Bao_Mat_Va_Cryptography
Bài học: 01_secrets_hashlib_va_ma_hoa.py
Tags: #security #cryptography #secrets #hashlib #sha256 #timing_attack #hmac
Cấp độ: Nâng cao đến Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt `random` (giả ngẫu nhiên) và `secrets` (ngẫu nhiên bảo mật mật mã học CSPRNG).
2. Băm mật khẩu an toàn 1 chiều với `hashlib.sha256` và kỹ thuật thêm muối (Salting).
3. Phòng chống tấn công phân tích thời gian (Timing Attacks) với `hmac.compare_digest()`.
"""

import hmac
import hashlib
import secrets


def sinh_token_bao_mat(so_byte: int = 32) -> str:
    """Sinh token ngẫu nhiên bảo mật cao dùng làm mã xác thực API hoặc Reset Password."""
    # secrets sử dụng bộ sinh ngẫu nhiên an toàn của hệ điều hành (/dev/urandom)
    return secrets.token_hex(so_byte)


def bam_mat_khau(mat_khau_tho: str) -> tuple[str, str]:
    """
    Băm mật khẩu kết hợp với Muối (Salt) ngẫu nhiên để chống tấn công Rainbow Table.
    """
    muoi = secrets.token_hex(16)
    du_lieu_ket_hop = (mat_khau_tho + muoi).encode("utf-8")
    ma_bam = hashlib.sha256(du_lieu_ket_hop).hexdigest()
    return ma_bam, muoi


def xac_thuc_mat_khau(mat_khau_nhap: str, ma_bam_goc: str, muoi: str) -> bool:
    """
    Xác thực mật khẩu người dùng gõ vào.
    Sử dụng hmac.compare_digest() để so sánh chuỗi trong thời gian hằng số (Constant Time),
    ngăn chặn hacker đo thời gian phản hồi mili-giây để dò từng ký tự.
    """
    du_lieu_kiem_tra = (mat_khau_nhap + muoi).encode("utf-8")
    ma_bam_kiem_tra = hashlib.sha256(du_lieu_kiem_tra).hexdigest()
    return hmac.compare_digest(ma_bam_goc, ma_bam_kiem_tra)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 12_01: BẢO MẬT VÀ MÃ HÓA VỚI SECRETS VÀ HASHLIB")
    print("=" * 70)

    # 1. Sinh Token
    print("\n--- 1. SINH TOKEN XÁC THỰC AN TOÀN CAO VỚI SECRETS ---")
    token = sinh_token_bao_mat(16)
    print(f"--- OUTPUT ---: Token ngẫu nhiên (32 ký tự hex): {token}")

    # 2. Băm mật khẩu với Salt
    print("\n--- 2. BĂM MẬT KHẨU AN TOÀN 1 CHIỀU (SHA-256 + SALT) ---")
    password_goc = "MatKhauSieuKho123@#"
    print(f"--- INPUT ---: Mật khẩu gốc = '{password_goc}'")

    ma_bam, muoi = bam_mat_khau(password_goc)
    print("--- OUTPUT ---:")
    print(f"  * Chuỗi muối (Salt) ngẫu nhiên: {muoi}")
    print(f"  * Mã băm SHA-256 lưu DB       : {ma_bam}")

    # 3. So khớp an toàn chống Timing Attack
    print("\n--- 3. XÁC THỰC MẬT KHẨU VỚI HMAC.COMPARE_DIGEST ---")
    dung = xac_thuc_mat_khau("MatKhauSieuKho123@#", ma_bam, muoi)
    sai = xac_thuc_mat_khau("MatKhauSai", ma_bam, muoi)

    print("--- OUTPUT ---:")
    print(f"  * Thử nhập đúng mật khẩu: {dung} (Đăng nhập thành công)")
    print(f"  * Thử nhập sai mật khẩu : {sai} (Từ chối truy cập)")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap
Bài học: TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py
Tags: #template #new_version #extension #pep_template #future_python
Cấp độ: Khung sườn mở rộng (Extensible Boilerplate)
==============================================================================

HƯỚNG DẪN DÙNG FILE MẪU NÀY:
1. Khi có phiên bản Python mới (ví dụ Python 3.16), sao chép file này thành:
   `03_tinh_nang_python_316.py`
2. Cập nhật các thông số PEP, hàm minh họa có INPUT và OUTPUT.
3. Chạy kiểm thử: `python 03_tinh_nang_python_316.py`
"""

import sys

# ĐẶT PHIÊN BẢN PYTHON YÊU CẦU CHO TÍNH NĂNG MỚI NÀY
PHIEN_BAN_YEU_CAU = (3, 16)


def kiem_tra_phien_ban_tuong_thich() -> bool:
    """Kiểm tra điều kiện môi trường chạy."""
    hien_tai = (sys.version_info.major, sys.version_info.minor)
    if hien_tai < PHIEN_BAN_YEU_CAU:
        print(f"⚠️ CẢNH BÁO: Bài học này thiết kế cho Python {PHIEN_BAN_YEU_CAU[0]}.{PHIEN_BAN_YEU_CAU[1]}+")
        print(f"   Phiên bản hiện tại của bạn là {hien_tai[0]}.{hien_tai[1]}. Một số cú pháp có thể chưa được hỗ trợ.")
        return False
    return True


def demo_tinh_nang_moi_so_1() -> None:
    """
    Minh họa tính năng mới theo số hiệu PEP-XXX.
    
    === BÀI TOÁN MINH HỌA ===
    INPUT: [Mô tả dữ liệu kiểm thử đưa vào]
    OUTPUT: [Kết quả mong đợi nhận được]
    """
    print("\n--- 1. MINH HỌA TÍNH NĂNG MỚI (PEP-XXXX) ---")
    
    # 1. Giả lập Input
    du_lieu_dau_vao = "Dữ liệu mẫu"
    print("--- INPUT ---")
    print(f"du_lieu_dau_vao = {du_lieu_dau_vao}")

    # 2. Xử lý logic tính năng mới
    ket_qua = f"Đã xử lý: {du_lieu_dau_vao}"

    # 3. Hiển thị Output
    print("--- OUTPUT ---")
    print(f"Kết quả thu được: {ket_qua}")


def main() -> None:
    print("=" * 70)
    print("📘 KHUNG CẬP NHẬT TÍNH NĂNG PHIÊN BẢN PYTHON MỚI")
    print("=" * 70)

    kiem_tra_phien_ban_tuong_thich()
    demo_tinh_nang_moi_so_1()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất kiểm thử tính năng phiên bản mới!")
    print("=" * 70)


if __name__ == "__main__":
    main()


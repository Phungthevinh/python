"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap
Bài học: 02_tinh_nang_python_314_315.py
Tags: #python314 #python315 #annotationlib #deferred_evaluation #pep649 #pep749
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Tìm hiểu chi tiết cơ chế Trì hoãn phân giải chú thích (PEP 649 / PEP 749).
2. Sử dụng thư viện chuẩn mới `annotationlib` với các định dạng kiểm tra: VALUE, FORWARDREF, SOURCE.
3. Khám phá các cờ trạng thái thông dịch viên Python 3.15 runtime (`sys.flags`).
"""

import sys


# Hàm mẫu chứa Type Annotations tham chiếu xuôi
def xu_ly_giao_dich(tai_khoan_id: int, so_tien: float) -> dict[str, str | float]:
    return {"status": "SUCCESS", "id": str(tai_khoan_id), "amount": so_tien}


def demo_annotationlib_315() -> None:
    """
    Minh họa module annotationlib được giới thiệu chuẩn hóa từ Python 3.14 - 3.15.
    """
    print("\n--- 1. TRUY XUẤT ANNOTATIONS VỚI ANNOTATIONLIB (PEP 649 / 749) ---")
    
    try:
        import annotationlib
        print("  -> Module 'annotationlib' có sẵn trong runtime.")
        
        # 1. Định dạng VALUE (Được tính toán ra đối tượng kiểu thực tế)
        val_ann = annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.VALUE)
        print(f"  * Format.VALUE     : {val_ann}")

        # 2. Định dạng FORWARDREF (Giữ nguyên dưới dạng ForwardRef nếu chưa import)
        fwd_ann = annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.FORWARDREF)
        print(f"  * Format.FORWARDREF: {fwd_ann}")

        # 3. Định dạng SOURCE (Dưới dạng chuỗi code nguyên bản)
        src_ann = annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.SOURCE)
        print(f"  * Format.SOURCE    : {src_ann}")

    except (ImportError, AttributeError) as e:
        print(f"  * Runtime hiện tại sử dụng __annotations__ mặc định: {xu_ly_giao_dich.__annotations__}")


def demo_runtime_flags_315() -> None:
    """
    Kiểm tra các cờ runtime của Python 3.15.
    """
    print("\n--- 2. THÔNG SỐ RUNTIME CỦA PYTHON 3.15 ---")
    print(f"Phiên bản : {sys.version}")
    print(f"Byteorder : {sys.byteorder} (Thứ tự byte endian)")
    print(f"Tối ưu hóa: Optimize flag = {sys.flags.optimize}")
    if hasattr(sys, "_is_gil_enabled"):
        print(f"Khóa GIL  : Enabled = {sys._is_gil_enabled()}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 08_02: TÍNH NĂNG VÀ CƠ CHẾ NỀN TẢNG PYTHON 3.14 VÀ 3.15")
    print("=" * 70)
    print("--- INPUT ---: Phân tích hàm xu_ly_giao_dich và thông số hệ thống")
    print("--- OUTPUT ---:")
    demo_annotationlib_315()
    demo_runtime_flags_315()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


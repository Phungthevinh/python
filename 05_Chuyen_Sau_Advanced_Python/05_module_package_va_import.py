"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 05_module_package_va_import.py
Tags: #module #package #import #sys_path #__name__ #circular_import
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất Module (.py) và Package (thư mục chứa __init__.py).
2. Nắm vững bí mật của `if __name__ == '__main__':`.
3. Khám phá cơ chế tìm kiếm module qua `sys.path`.
4. Nhận diện và hóa giải bẫy Circular Import (nhập vòng tròn).
"""

import sys
import tempfile
from pathlib import Path

# PEP 810 (Python 3.15+): Explicit Lazy Import ở cấp module (không đặt trong hàm)
lazy import fractions


# ============================================================================
# 1. BẢN CHẤT CỦA __name__ VÀ `if __name__ == '__main__':`
# ============================================================================
def demo_bien_name():
    print("[PHẦN 1: BÍ MẬT BIẾN __name__]")
    print(f"Giá trị hiện tại của __name__ trong tệp này là: '{__name__}'")
    if __name__ == "__main__":
        print("-> Tệp này đang được CHẠY TRỰC TIẾP từ dòng lệnh!")
    else:
        print("-> Tệp này đang được một tệp khác IMPORT vào!")


# ============================================================================
# 2. CƠ CHẾ SYS.PATH VÀ TẠO PACKAGE ĐỘC LẬP TẠM THỜI ĐỂ MINH HỌA
# ============================================================================
def demo_package_va_import():
    print("\n[PHẦN 2: THỰC NGHIỆM TẠO VÀ IMPORT PACKAGE]")
    # Tạo thư mục tạm thời để làm phòng thí nghiệm package
    with tempfile.TemporaryDirectory() as temp_dir:
        root = Path(temp_dir)
        pkg = root / "kho_tien_ich"
        pkg.mkdir()

        # Tạo file __init__.py quy định __all__
        init_file = pkg / "__init__.py"
        init_file.write_text(
            '"""Package kho_tien_ich"""\n'
            'from .toan_hoc import cong, nhan\n'
            '__all__ = ["cong", "nhan"]\n',
            encoding="utf-8"
        )

        # Tạo module con toan_hoc.py
        toan_file = pkg / "toan_hoc.py"
        toan_file.write_text(
            'def cong(x, y): return x + y\n'
            'def nhan(x, y): return x * y\n'
            'def chia(x, y): return x / y\n',
            encoding="utf-8"
        )

        # Đưa thư mục tạm vào đầu danh sách sys.path để Python tìm thấy
        sys.path.insert(0, str(root))

        # Thực hiện import module từ package vừa tạo động
        import kho_tien_ich
        from kho_tien_ich import cong, nhan

        print("Import thành công từ package:", kho_tien_ich.__name__)
        print("Kết quả cong(10, 5) =", cong(10, 5))
        print("Kết quả nhan(10, 5) =", nhan(10, 5))
        print("Danh sách public export (__all__):", kho_tien_ich.__all__)

        # Dọn dẹp sys.path
        sys.path.remove(str(root))


# ============================================================================
# 3. NGUYÊN NHÂN VÀ CÁCH CHỮA CIRCULAR IMPORT (IMPORT VÒNG TRÒN)
# ============================================================================
def demo_circular_import():
    print("\n[PHẦN 3: BẪY CIRCULAR IMPORT & CÁCH GIẢI QUYẾT]")
    print("Mô hình lỗi kinh điển:")
    print("  File A.py:  'from B import ham_b'  -> nhảy sang nạp B")
    print("  File B.py:  'from A import ham_a'  -> nhảy ngược lại nạp A (lúc này A chưa xong!)")
    print("  => Lỗi: ImportError: cannot import name ... from partially initialized module")
    print("\n3 Cách khắc phục chuẩn mực:")
    print("  1. Di chuyển lệnh 'import' vào BÊN TRONG thân hàm (Local import) khi thực sự cần dùng.")
    print("  2. Tách các hàm/biến dùng chung sang một file thứ ba C.py (Shared/Core module).")
    print("  3. Sử dụng 'import A' thay vì 'from A import ham_a' để truy cập qua namespace.")


# ============================================================================
# 4. EXPLICIT LAZY IMPORTS (PEP 810 - PYTHON 3.15+)
# ============================================================================
def demo_lazy_import():
    print("\n[PHẦN 4: EXPLICIT LAZY IMPORTS (PEP 810 - PYTHON 3.15)]")
    print(f"  * Trước khi truy cập, 'fractions' đã nạp trong sys.modules? {'fractions' in sys.modules}")
    ket_qua = fractions.Fraction(3, 4)
    print(f"  * Sau khi dùng fractions.Fraction(3, 4) = {ket_qua} | đã nạp? {'fractions' in sys.modules}")


def main():
    print("=" * 70)
    print("BÀI 05: MODULE, PACKAGE VÀ CƠ CHẾ IMPORT TRONG PYTHON")
    print("=" * 70)

    demo_bien_name()
    demo_package_va_import()
    demo_circular_import()
    demo_lazy_import()

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 05 MODULE VÀ PACKAGE!")
    print("=" * 70)


if __name__ == "__main__":
    main()


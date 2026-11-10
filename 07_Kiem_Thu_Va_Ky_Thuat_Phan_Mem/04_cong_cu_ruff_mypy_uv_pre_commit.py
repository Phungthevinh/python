"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 04_cong_cu_ruff_mypy_uv_pre_commit.py
Tags: #uv #ruff #mypy #type_check #pre_commit #pyproject_toml
Cấp độ: Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Tiếp cận hệ sinh thái công cụ phát triển Python hiện đại nhất (Modern Tooling).
2. Hiểu cách uv thay thế pip, virtualenv, poetry với tốc độ cực nhanh.
3. Dùng Ruff để tự động sửa lỗi cú pháp, sắp xếp import và định dạng code.
4. Hiểu kiểm tra kiểu tĩnh (Type Checking) với Mypy / Pyright.
5. Thiết lập quy trình tự động hóa chất lượng code với Pre-commit Hook.
"""

import sys
import shutil
import subprocess


# ============================================================================
# 1. MINH HỌA CODE CẦN ĐƯỢC RUFF VÀ MYPY KIỂM TRA
# ============================================================================
def ham_mau_chuan(ten: str, tuoi: int) -> str:
    """Hàm viết chuẩn Type Hinting theo phong cách Python hiện đại"""
    return f"Xin chào {ten.title()}, năm nay bạn {tuoi} tuổi."


def ham_loi_type_hint():
    """Hàm cố tình chứa lỗi kiểu dữ liệu để minh họa Mypy phát hiện"""
    # ten là int thay vì str, tuoi là str thay vì int
    # Python vẫn chạy bình thường lúc runtime (duck typing)
    # NHƯNG Mypy sẽ báo lỗi ngay từ trước khi chạy code!
    pass


# ============================================================================
# 2. KIỂM TRA MÔI TRƯỜNG VÀ CÔNG CỤ HIỆN CÓ
# ============================================================================
def kiem_tra_cong_cu():
    print("[PHẦN 1: KIỂM TRA BỘ CÔNG CỤ PYTHON HIỆN ĐẠI]")
    cong_cu = ["uv", "ruff", "mypy", "git"]
    for cc in cong_cu:
        duong_dan = shutil.which(cc)
        trang_thai = f"🟢 ĐÃ CÀI ĐẶT ({duong_dan})" if duong_dan else "⚪ Chưa cài (có thể cài thêm)"
        print(f"  - Công cụ {cc:<10}: {trang_thai}")


# ============================================================================
# 3. MẪU CẤU HÌNH PYPROJECT.TOML CHUẨN DOANH NGHIỆP
# ============================================================================
def in_mau_cau_hinh_pyproject():
    print("\n[PHẦN 2: MẪU CẤU HÌNH PYPROJECT.TOML TÍCH HỢP RUFF & MYPY]")
    mau_toml = """
[project]
name = "du-an-python-chuan"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "pydantic>=2.0",
]

[tool.ruff]
line-length = 88
target-version = "py313"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"] # Pyflakes, Pycodestyle, Isort, Pyupgrade, Bugbear
ignore = ["E501"] # Bỏ qua cảnh báo dòng dài quá 88 ký tự nếu có

[tool.mypy]
python_version = "3.13"
strict = true
warn_return_any = true
warn_unused_configs = true
"""
    print(mau_toml.strip())


# ============================================================================
# 4. HƯỚNG DẪN DÙNG CÁC LỆNH NHANH
# ============================================================================
def huong_dan_lenh():
    print("\n[PHẦN 3: CÁC LỆNH BỎ TÚI CỦA LẬP TRÌNH VIÊN]")
    print("1. Với UV (Trình quản lý siêu tốc):")
    print("   uv venv                 -> Tạo môi trường ảo chỉ trong 10 mili-giây")
    print("   uv pip install ruff mypy -> Cài đặt thư viện với tốc độ tên lửa")
    print("   uv run python main.py   -> Chạy script trong môi trường ảo ngay")
    print("\n2. Với RUFF (Format & Lint):")
    print("   ruff check .            -> Quét và phát hiện toàn bộ lỗi code trong dự án")
    print("   ruff check --fix .      -> Tự động sửa luôn các lỗi có thể sửa được")
    print("   ruff format .           -> Định dạng toàn bộ code đẹp mắt chuẩn chỉ")
    print("\n3. Với MYPY (Soi lỗi kiểu dữ liệu):")
    print("   mypy .                  -> Quét toàn bộ lỗi sai type hint mà không cần chạy code")


def main():
    print("=" * 70)
    print("BÀI 04: BỘ CÔNG CỤ NÂNG CAO NĂNG SUẤT LẬP TRÌNH (UV, RUFF, MYPY)")
    print("=" * 70)

    kiem_tra_cong_cu()
    in_mau_cau_hinh_pyproject()
    huong_dan_lenh()

    # Chạy thử nghiệm hàm chuẩn
    ket_qua = ham_mau_chuan("nguyễn văn an", 25)
    print(f"\nKiểm tra hàm mẫu: {ket_qua}")

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 04 CÔNG CỤ CHUYÊN NGHIỆP!")
    print("=" * 70)


if __name__ == "__main__":
    main()


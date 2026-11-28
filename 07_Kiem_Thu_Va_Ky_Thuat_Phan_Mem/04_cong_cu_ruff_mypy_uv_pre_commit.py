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

import shutil


# ============================================================================
# 1. MINH HỌA CODE CẦN ĐƯỢC RUFF VÀ TYPE CHECKER KIỂM TRA
# ============================================================================
def ham_mau_chuan(ten: str, tuoi: int) -> str:
    """Hàm viết chuẩn Type Hinting theo phong cách Python hiện đại."""
    return f"Xin chào {ten.title()}, năm nay bạn {tuoi} tuổi."


def kiem_tra_tuoi_hop_le(tuoi: int | None) -> str:
    """Minh họa narrowing kiểu dữ liệu an toàn cho ty / Pyrefly / Mypy."""
    if tuoi is None:
        return "Chưa cung cấp tuổi"
    return f"Tuổi hợp lệ: {tuoi}"


# ============================================================================
# 2. KIỂM TRA MÔI TRƯỜNG VÀ CÔNG CỤ HIỆN CÓ
# ============================================================================
def kiem_tra_cong_cu() -> None:
    print("[PHẦN 1: KIỂM TRA BỘ CÔNG CỤ PYTHON HIỆN ĐẠI (2026)]")
    cong_cu = ["uv", "ruff", "ty", "pyrefly", "mypy", "git"]
    print(f"--- INPUT ---: Danh sách công cụ kiểm tra = {cong_cu}")
    print("--- OUTPUT ---:")
    for cc in cong_cu:
        duong_dan = shutil.which(cc)
        trang_thai = (
            f"🟢 ĐÃ CÀI ĐẶT ({duong_dan})"
            if duong_dan
            else "⚪ Chưa cài (có thể cài thêm)"
        )
        print(f"  - Công cụ {cc:<10}: {trang_thai}")


# ============================================================================
# 3. MẪU CẤU HÌNH PYPROJECT.TOML CHUẨN DOANH NGHIỆP (PEP 735)
# ============================================================================
def in_mau_cau_hinh_pyproject() -> None:
    print("\n[PHẦN 2: MẪU CẤU HÌNH PYPROJECT.TOML TÍCH HỢP PEP 735, RUFF & TYPE CHECKER]")
    mau_toml = """
[project]
name = "du-an-python-chuan"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "pydantic>=2.10",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.9",
    "ty", # Hoặc "pyrefly" / "mypy>=1.14"
]

[tool.ruff]
line-length = 88
target-version = "py315"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"] # Pycodestyle, Pyflakes, Isort, Pyupgrade, Bugbear
ignore = ["E501"]

[tool.mypy]
python_version = "3.15"
strict = true
warn_return_any = true
warn_unused_configs = true
"""
    print(mau_toml.strip())


# ============================================================================
# 4. HƯỚNG DẪN DÙNG CÁC LỆNH NHANH
# ============================================================================
def huong_dan_lenh() -> None:
    print("\n[PHẦN 3: CÁC LỆNH BỎ TÚI CỦA LẬP TRÌNH VIÊN]")
    print("1. Với UV (Trình quản lý dự án & môi trường siêu tốc):")
    print("   uv init my-app          -> Khởi tạo dự án chuẩn pyproject.toml")
    print("   uv add --dev ruff ty    -> Thêm công cụ dev vào [dependency-groups]")
    print("   uv sync                 -> Đồng bộ toàn bộ thư viện từ uv.lock")
    print("   uv run pytest           -> Chạy test ngay trong môi trường ảo")
    print("\n2. Với RUFF (Format & Lint):")
    print("   uv run ruff check .     -> Quét và phát hiện toàn bộ lỗi code")
    print("   uv run ruff check --fix . -> Tự động sửa lỗi có thể sửa được")
    print("   uv run ruff format .    -> Định dạng toàn bộ code chuẩn PEP 8")
    print("\n3. Với TYPE CHECKER (ty / Pyrefly / Mypy):")
    print("   uv run ty check         -> Kiểm tra kiểu siêu tốc (Astral, Rust)")
    print("   uv run pyrefly check    -> Kiểm tra kiểu hiệu năng cao (Meta, Rust)")
    print("   uv run mypy .           -> Kiểm tra kiểu truyền thống ổn định")


def main() -> None:
    print("=" * 70)
    print("BÀI 04: BỘ CÔNG CỤ NÂNG CAO NĂNG SUẤT (UV, RUFF, TY/PYREFLY/MYPY)")
    print("=" * 70)

    kiem_tra_cong_cu()
    in_mau_cau_hinh_pyproject()
    huong_dan_lenh()

    # Chạy thử nghiệm hàm chuẩn
    print("\n--- INPUT ---: ham_mau_chuan('nguyễn văn an', 25), kiem_tra_tuoi_hop_le(None)")
    ket_qua = ham_mau_chuan("nguyễn văn an", 25)
    ket_qua_tuoi = kiem_tra_tuoi_hop_le(None)
    print(f"--- OUTPUT ---: {ket_qua} | {ket_qua_tuoi}")

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 04 CÔNG CỤ CHUYÊN NGHIỆP!")
    print("=" * 70)


if __name__ == "__main__":
    main()


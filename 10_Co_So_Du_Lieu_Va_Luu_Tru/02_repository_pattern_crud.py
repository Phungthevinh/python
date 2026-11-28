"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 10_Co_So_Du_Lieu_Va_Luu_Tru
Bài học: 02_repository_pattern_crud.py
Tags: #repository_pattern #crud #design_patterns #dataclass #sqlite3
Cấp độ: Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Áp dụng Design Pattern: Mẫu Thiết Kế Repository trong kiến trúc phân tầng.
2. Tách biệt hoàn toàn tầng Logic nghiệp vụ (Domain Logic) và tầng Lưu trữ (Data Access Layer).
3. Triển khai đầy đủ các thao tác CRUD (Create, Read, Update, Delete) chuẩn chỉnh.
"""

from contextlib import closing
import sqlite3
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class SanPhamEntity:
    id: int | None
    ten: str
    gia: float
    so_luong: int


class ISanPhamRepository(Protocol):
    """Giao thức trừu tượng định nghĩa hợp đồng lưu trữ."""
    def them(self, sp: SanPhamEntity) -> SanPhamEntity: ...
    def tim_theo_id(self, sp_id: int) -> SanPhamEntity | None: ...
    def cap_nhat_gia(self, sp_id: int, gia_moi: float) -> bool: ...
    def xoa(self, sp_id: int) -> bool: ...
    def lay_tat_ca(self) -> list[SanPhamEntity]: ...


class SQLiteSanPhamRepository:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS san_pham (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ten TEXT NOT NULL,
                    gia REAL NOT NULL,
                    so_luong INTEGER NOT NULL
                )
            """)

    def them(self, sp: SanPhamEntity) -> SanPhamEntity:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO san_pham (ten, gia, so_luong) VALUES (?, ?, ?)",
                (sp.ten, sp.gia, sp.so_luong)
            )
            sp.id = cursor.lastrowid
            return sp

    def tim_theo_id(self, sp_id: int) -> SanPhamEntity | None:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM san_pham WHERE id = ?", (sp_id,))
            row = cursor.fetchone()
            if row:
                return SanPhamEntity(id=row["id"], ten=row["ten"], gia=row["gia"], so_luong=row["so_luong"])
            return None

    def cap_nhat_gia(self, sp_id: int, gia_moi: float) -> bool:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE san_pham SET gia = ? WHERE id = ?", (gia_moi, sp_id))
            return cursor.rowcount > 0

    def xoa(self, sp_id: int) -> bool:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM san_pham WHERE id = ?", (sp_id,))
            return cursor.rowcount > 0

    def lay_tat_ca(self) -> list[SanPhamEntity]:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM san_pham")
            return [
                SanPhamEntity(id=r["id"], ten=r["ten"], gia=r["gia"], so_luong=r["so_luong"])
                for r in cursor.fetchall()
            ]


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 10_02: REPOSITORY DESIGN PATTERN VÀ THAO TÁC CRUD")
    print("=" * 70)

    db_file = Path(tempfile.gettempdir()) / "test_repo.db"
    if db_file.exists():
        db_file.unlink()

    repo = SQLiteSanPhamRepository(db_file)

    # 1. CREATE
    print("\n--- 1. TẠO MỚI (CREATE) QUA REPOSITORY ---")
    sp_a = repo.them(SanPhamEntity(id=None, ten="Màn hình Dell UltraSharp", gia=12_000_000.0, so_luong=5))
    sp_b = repo.them(SanPhamEntity(id=None, ten="Bàn phím cơ Keychron", gia=2_500_000.0, so_luong=15))
    print("--- INPUT ---: Thêm 2 thực thể sản phẩm vào cơ sở dữ liệu")
    print("--- OUTPUT ---:")
    print(f"  * Đã lưu sp_a với id={sp_a.id}: {sp_a}")
    print(f"  * Đã lưu sp_b với id={sp_b.id}: {sp_b}")

    # 2. READ & UPDATE
    print("\n--- 2. ĐỌC VÀ CẬP NHẬT GIÁ (READ & UPDATE) ---")
    print(f"--- INPUT ---: Cập nhật giá sản phẩm #{sp_a.id} thành 11,500,000 VND")
    repo.cap_nhat_gia(sp_a.id, 11_500_000.0)  # type: ignore
    sp_cap_nhat = repo.tim_theo_id(sp_a.id)    # type: ignore
    print("--- OUTPUT ---:")
    print(f"  * Dữ liệu sau cập nhật: {sp_cap_nhat}")

    # 3. LIST ALL
    print("\n--- 3. TRUY VẤN TOÀN BỘ DANH SÁCH (READ ALL) ---")
    danh_sach = repo.lay_tat_ca()
    print("--- OUTPUT ---:")
    for sp in danh_sach:
        print(f"  -> [{sp.id}] {sp.ten:<28} | Giá: {sp.gia:>12,.0f} VND | Tồn: {sp.so_luong}")

    # 4. DELETE
    print("\n--- 4. XÓA BẢN GHI (DELETE) ---")
    print(f"--- INPUT ---: Xóa sản phẩm #{sp_b.id} khỏi cơ sở dữ liệu")
    da_xoa = repo.xoa(sp_b.id)  # type: ignore
    print("--- OUTPUT ---:")
    print(f"  * Xóa thành công: {da_xoa}")
    print(f"  * Số lượng sản phẩm còn lại: {len(repo.lay_tat_ca())}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


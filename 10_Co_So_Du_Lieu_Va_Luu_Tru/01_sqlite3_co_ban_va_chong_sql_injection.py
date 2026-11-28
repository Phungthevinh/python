"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 10_Co_So_Du_Lieu_Va_Luu_Tru
Bài học: 01_sqlite3_co_ban_va_chong_sql_injection.py
Tags: #sqlite3 #sql_injection #parameterized_queries #transactions #row_factory
Cấp độ: Trung cấp đến Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng thư viện chuẩn `sqlite3` trong Python không cần cài thêm package ngoài.
2. Phòng chống triệt để lỗ hổng SQL Injection bằng Parameterized Queries (`?` placeholders).
3. Sử dụng `sqlite3.Row` để truy xuất cột theo tên như một Dictionary.
4. Quản trị Giao dịch (Transaction) an toàn với cơ chế tự động Commit và Rollback khi có lỗi.
"""

from contextlib import closing
import sqlite3
from pathlib import Path
import tempfile


def khoi_tao_database(db_path: Path) -> None:
    """Tạo bảng người dùng mẫu."""
    with closing(sqlite3.connect(db_path)) as conn, conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS nguoi_dung (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                so_du REAL DEFAULT 0.0
            )
        """)


def them_nguoi_dung_an_toan(db_path: Path, username: str, email: str, so_du: float) -> int:
    """
    Thêm bản ghi an toàn với tham số Parameterized Query.
    TUYỆT ĐỐI KHÔNG dùng f-string ghép chuỗi SQL vì sẽ bị SQL Injection!
    """
    with closing(sqlite3.connect(db_path)) as conn, conn:
        cursor = conn.cursor()
        # Dùng dấu ? làm placeholder tham số
        cursor.execute(
            "INSERT INTO nguoi_dung (username, email, so_du) VALUES (?, ?, ?)",
            (username, email, so_du)
        )
        return cursor.lastrowid or 0


def tim_nguoi_dung(db_path: Path, username: str) -> dict[str, str | float | int] | None:
    """Tra cứu người dùng với sqlite3.Row giúp đọc dữ liệu theo tên cột."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row  # Cho phép truy cập record["email"]
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM nguoi_dung WHERE username = ?", (username,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None


def chuyen_khoan_an_toan(db_path: Path, nguoi_gui: str, nguoi_nhan: str, so_tien: float) -> bool:
    """
    Minh họa Transaction: Trừ tiền người gửi và cộng tiền người nhận trong cùng 1 phiên.
    Nếu có bất kỳ lỗi nào xảy ra ở giữa, toàn bộ giao dịch sẽ bị Rollback.
    """
    if so_tien <= 0:
        print("  ❌ Giao dịch thất bại: Số tiền chuyển phải lớn hơn 0!")
        return False

    with closing(sqlite3.connect(db_path)) as conn:
        try:
            cursor = conn.cursor()
            # Bước 1: Trừ tiền người gửi
            cursor.execute("UPDATE nguoi_dung SET so_du = so_du - ? WHERE username = ? AND so_du >= ?", 
                           (so_tien, nguoi_gui, so_tien))
            if cursor.rowcount == 0:
                raise ValueError(f"Tài khoản '{nguoi_gui}' không đủ số dư hoặc không tồn tại!")

            # Bước 2: Cộng tiền người nhận
            cursor.execute("UPDATE nguoi_dung SET so_du = so_du + ? WHERE username = ?", 
                           (so_tien, nguoi_nhan))
            if cursor.rowcount == 0:
                raise ValueError(f"Tài khoản người nhận '{nguoi_nhan}' không tồn tại!")

            # Nếu tất cả các lệnh đều thành công, commit giao dịch
            conn.commit()
            return True
        except Exception as e:
            # Tự động hủy bỏ các thay đổi dở dang
            conn.rollback()
            print(f"  ❌ Giao dịch thất bại: {e}. Đã Rollback an toàn!")
            return False


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 10_01: CƠ SỞ DỮ LIỆU SQLITE3 VÀ PHÒNG CHỐNG SQL INJECTION")
    print("=" * 70)

    db_file = Path(tempfile.gettempdir()) / "test_bank.db"
    if db_file.exists():
        db_file.unlink()

    khoi_tao_database(db_file)

    # 1. Thêm dữ liệu an toàn
    print("\n--- 1. THÊM NGƯỜI DÙNG AN TOÀN (PARAMETERIZED QUERIES) ---")
    print("--- INPUT ---: Thêm 2 tài khoản: 'alice' (1,000,000 VND) và 'bob' (200,000 VND)")
    them_nguoi_dung_an_toan(db_file, "alice", "alice@example.com", 1_000_000.0)
    them_nguoi_dung_an_toan(db_file, "bob", "bob@example.com", 200_000.0)

    print("--- OUTPUT ---:")
    alice_info = tim_nguoi_dung(db_file, "alice")
    bob_info = tim_nguoi_dung(db_file, "bob")
    print(f"  * Alice: {alice_info}")
    print(f"  * Bob  : {bob_info}")

    # 2. Giao dịch Transaction hợp lệ
    print("\n--- 2. THỰC HIỆN GIAO DỊCH CHUYỂN TIỀN (TRANSACTION SUCCESS) ---")
    print("--- INPUT ---: Alice chuyển cho Bob 300,000 VND")
    thanh_cong = chuyen_khoan_an_toan(db_file, "alice", "bob", 300_000.0)
    print("--- OUTPUT ---:")
    print(f"  * Kết quả chuyển: {'Thành công' if thanh_cong else 'Thất bại'}")
    print(f"  * Alice sau chuyển: {tim_nguoi_dung(db_file, 'alice')['so_du']:,.0f} VND")
    print(f"  * Bob sau nhận    : {tim_nguoi_dung(db_file, 'bob')['so_du']:,.0f} VND")

    # 3. Giao dịch lỗi kích hoạt Rollback
    print("\n--- 3. TRANSACTION ROLLBACK KHI SỐ DƯ KHÔNG ĐỦ ---")
    print("--- INPUT ---: Alice cố chuyển cho Bob 5,000,000 VND (Số dư hiện chỉ còn 700k)")
    print("--- OUTPUT ---:")
    chuyen_khoan_an_toan(db_file, "alice", "bob", 5_000_000.0)
    print(f"  * Số dư Alice không bị thay đổi: {tim_nguoi_dung(db_file, 'alice')['so_du']:,.0f} VND")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


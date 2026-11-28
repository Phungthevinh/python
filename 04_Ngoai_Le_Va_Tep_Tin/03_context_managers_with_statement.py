"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 03_context_managers_with_statement.py
Tags: #context_manager #with_statement #enter_exit #contextlib #suppress #redirect_stdout
Cấp độ: Trung cấp đến Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất câu lệnh `with` trong việc giải phóng tài nguyên tự động.
2. Xây dựng Context Manager bằng Lớp với `__enter__` và `__exit__`.
3. Làm chủ cơ chế dập tắt ngoại lệ (Exception Suppression: `__exit__` trả về `True`).
4. Xây dựng Context Manager gọn nhẹ bằng `@contextlib.contextmanager`.
5. Quản lý đồng thời nhiều tài nguyên bằng cú pháp ngoặc đơn `with (...)`.
6. Sử dụng các công cụ tiện ích từ module `contextlib`: `suppress` và `redirect_stdout`.
==============================================================================
"""

import io
import tempfile
import time
from collections.abc import Generator
from contextlib import ExitStack, contextmanager, redirect_stdout, suppress
from pathlib import Path
from typing import Any


# ==============================================================================
# 1. CLASS-BASED CONTEXT MANAGER: ĐO THỜI GIAN & DẬP TẮT LỖI
# ==============================================================================

class BoDemThoiGian:
    """Đo đạc thời gian thực thi của một đoạn mã."""
    def __init__(self, ten_tac_vu: str) -> None:
        self.ten_tac_vu = ten_tac_vu
        self.thoi_gian_bat_dau: float = 0.0

    def __enter__(self) -> BoDemThoiGian:
        self.thoi_gian_bat_dau = time.perf_counter()
        print(f"  [START] Bắt đầu tác vụ: '{self.ten_tac_vu}'...")
        # Giá trị trả về ở đây chính là biến được gán sau từ khóa 'as'
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool:
        thoi_gian_chay = (time.perf_counter() - self.thoi_gian_bat_dau) * 1000
        print(f"  [END] Tác vụ '{self.ten_tac_vu}' hoàn tất trong: {thoi_gian_chay:.3f} ms")
        # Trả về False để ngoại lệ (nếu có) tiếp tục nổi lên bình thường
        return False


class BoQuaLoiChiaChoKhong:
    """Minh họa cơ chế Exception Suppression: Trả về True trong __exit__."""
    def __enter__(self) -> BoQuaLoiChiaChoKhong:
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool:
        if exc_type is ZeroDivisionError:
            print(f"  🛡️ [DẬP TẮT NGOẠI LỆ]: Đã phát hiện {exc_val}, dập tắt lỗi an toàn để code chạy tiếp!")
            return True  # Nuốt lỗi thành công, chương trình không bị sập!
        return False     # Các lỗi khác vẫn cho nổ bình thường


# ==============================================================================
# 2. FUNCTION-BASED CONTEXT MANAGER: @contextmanager
# ==============================================================================

@contextmanager
def ket_noi_dich_vu(ten_dich_vu: str) -> Generator[str, None, None]:
    """Tạo Context Manager dạng generator gọn nhẹ kèm khối bảo vệ try...finally."""
    print(f"  🔌 Thiết lập kết nối an toàn tới [{ten_dich_vu}]...")
    session_id = f"SESSION_{ten_dich_vu.upper()}_999"
    try:
        # yield nhường quyền điều khiển cho khối lệnh with
        yield session_id
    finally:
        # Khối finally LUÔN LUÔN được chạy khi thoát khỏi with (kể cả có lỗi)
        print(f"  🔒 Đã ngắt kết nối [{ten_dich_vu}] và dọn dẹp bộ nhớ.")


# ==============================================================================
# 3. THỰC THI KIỂM CHỨNG TẤT CẢ CÁC TRƯỜNG HỢP
# ==============================================================================

def main() -> None:
    print("=" * 75)
    print("📘 BÀI HỌC: QUẢN LÝ TÀI NGUYÊN VÀ CÂU LỆNH WITH TRONG PYTHON")
    print("=" * 75)

    # 1. Đo thời gian bằng Class Context Manager
    print("\n--- 1. CONTEXT MANAGER DẠNG CLASS (BỘ ĐẾM THỜI GIAN) ---")
    print("--- INPUT ---: Tính tổng của 500,000 số nguyên")
    print("--- OUTPUT ---:")
    with BoDemThoiGian("Tính toán số học lớn"):
        tong = sum(range(500_000))
    print(f"  Kết quả tính được: {tong:,}")

    # 2. Cơ chế nuốt lỗi an toàn (Exception Suppression)
    print("\n--- 2. CƠ CHẾ DẬP TẮT LỖI (EXCEPTION SUPPRESSION) VỚI RETURN TRUE ---")
    print("--- INPUT ---: Cố tình thực hiện phép chia 10 / 0 bên trong khối with")
    print("--- OUTPUT ---:")
    with BoQuaLoiChiaChoKhong():
        ket_qua = 10 / 0
    print("  -> Dòng code này VẪN CHẠY BÌNH THƯỜNG nhờ __exit__ trả về True!")

    # 3. Quản lý kết nối an toàn với @contextmanager
    print("\n--- 3. CONTEXT MANAGER DẠNG HÀM (@CONTEXTMANAGER) ---")
    print("--- INPUT ---: Mở phiên làm việc với dịch vụ PaymentGateway")
    print("--- OUTPUT ---:")
    with ket_noi_dich_vu("PaymentGateway") as session:
        print(f"     * Đang xử lý giao dịch qua cổng: {session}")

    # 4. Gom nhiều Context Manager bằng cú pháp ngoặc đơn with (...)
    print("\n--- 4. GOM NHIỀU CONTEXT MANAGER VỚI CÚ PHÁP NGOẶC ĐƠN WITH (...) ---")
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        tep_nguon = tmp_path / "nguon.txt"
        tep_dich = tmp_path / "dich.txt"
        tep_nguon.write_text("dữ liệu quan trọng cần sao chép", encoding="utf-8")

        # Mở đồng thời 2 tệp sạch đẹp bằng cặp ngoặc đơn
        with (
            open(tep_nguon, "r", encoding="utf-8") as f_in,
            open(tep_dich, "w", encoding="utf-8") as f_out,
        ):
            f_out.write(f_in.read().upper())

        print(f"  * Kết quả sao chép sang tệp đích: '{tep_dich.read_text(encoding='utf-8')}'")

    # 5. Tuyệt chiêu contextlib.suppress
    print("\n--- 5. TIỆN ÍCH CONTEXTLIB.SUPPRESS ---")
    tep_khong_ton_tai = Path("tep_ao_khong_co_that_123456.xyz")
    print(f"--- INPUT ---: Xóa tệp không tồn tại: {tep_khong_ton_tai}")
    print("--- OUTPUT ---:")
    # Thay vì viết try-except pass rườm rà, dùng suppress cực kỳ thanh lịch:
    with suppress(FileNotFoundError):
        tep_khong_ton_tai.unlink()
    print("  -> Lỗi FileNotFoundError được bỏ qua an toàn mà không làm sập ứng dụng!")

    # 6. Tuyệt chiêu contextlib.redirect_stdout
    print("\n--- 6. TIỆN ÍCH CONTEXTLIB.REDIRECT_STDOUT ---")
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        print("Dòng 1: Bí mật hệ thống")
        print("Dòng 2: Mã bảo mật OTP = 8899")
    noi_dung_chuyen_huong = buffer.getvalue()
    print(f"  * Dữ liệu đã hứng thành công từ lệnh print:\n{noi_dung_chuyen_huong.strip()}")

    # 7. Tuyệt chiêu contextlib.ExitStack (quản lý số lượng file động)
    print("\n--- 7. TIỆN ÍCH CONTEXTLIB.EXITSTACK (MỞ ĐỘNG NHIỀU TỆP) ---")
    with tempfile.TemporaryDirectory() as tmp_dir:
        cac_duong_dan = [Path(tmp_dir) / f"tep_{i}.txt" for i in range(1, 4)]
        for i, p in enumerate(cac_duong_dan, start=1):
            p.write_text(f"Tệp {i}", encoding="utf-8")

        with ExitStack() as stack:
            handles = [stack.enter_context(open(p, "r", encoding="utf-8")) for p in cac_duong_dan]
            ket_qua_doc = [h.read() for h in handles]
        print(f"  * Đọc đồng thời {len(ket_qua_doc)} tệp bằng ExitStack: {ket_qua_doc}")
        print(f"  * Tất cả tệp đã đóng sau khi thoát with? {all(h.closed for h in handles)}")

    print("\n" + "=" * 75)
    print("✅ BÀI HỌC HOÀN THÀNH: Bạn đã làm chủ 100% câu lệnh with và Context Managers!")
    print("=" * 75)


if __name__ == "__main__":
    main()

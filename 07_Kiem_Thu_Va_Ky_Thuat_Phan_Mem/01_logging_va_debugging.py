"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 01_logging_va_debugging.py
Tags: #logging #debugging #handlers #formatters #rotating_file #exc_info
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Thay thế hoàn toàn lệnh `print()` thô sơ bằng hệ thống `logging` chuẩn mực.
2. Nắm vững 5 cấp độ log: DEBUG, INFO, WARNING, ERROR, CRITICAL.
3. Cấu hình Handler đa kênh: Vừa hiển thị Terminal vừa ghi ra File xoay vòng.
4. Tự động chụp vết lỗi (Stack trace) với `logger.exception()` hoặc `exc_info=True`.
5. Quy tắc vàng đặt tên logger: `logging.getLogger(__name__)`.
"""

import logging
import sys
import tempfile
from logging.handlers import RotatingFileHandler
from pathlib import Path


def thiet_lap_logger(ten_logger: str, thu_muc_log: Path) -> logging.Logger:
    """Cấu hình logger tùy biến xuất ra cả Terminal và File xoay vòng trong thư mục chỉ định."""
    logger = logging.getLogger(ten_logger)
    logger.setLevel(logging.DEBUG)

    # Tránh gắn trùng lặp handler nếu hàm bị gọi nhiều lần
    if not logger.handlers:
        dinh_dang = logging.Formatter(
            fmt="%(asctime)s [%(levelname)-8s] (%(name)s): %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        # 1. Console Handler (Xuất ra màn hình)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(dinh_dang)
        logger.addHandler(console_handler)

        # 2. Rotating File Handler (Ghi ra file tự xoay vòng khi đạt 1MB, giữ tối đa 2 bản backup)
        thu_muc_log.mkdir(parents=True, exist_ok=True)
        file_handler = RotatingFileHandler(
            thu_muc_log / "ung_dung.log",
            maxBytes=1_000_000,
            backupCount=2,
            encoding="utf-8"
        )
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(dinh_dang)
        logger.addHandler(file_handler)

    return logger


def don_dep_logger(logger: logging.Logger) -> None:
    """Đóng toàn bộ handler để giải phóng file log sạch sẽ (quan trọng trên Windows)."""
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)


def xu_ly_don_hang(ma_don: str, so_tien: float, logger: logging.Logger) -> bool:
    """Mô phỏng quy trình xử lý đơn hàng có ghi nhận log chi tiết."""
    logger.info(f"Bắt đầu tiếp nhận đơn hàng #{ma_don} với giá trị {so_tien:,.0f} VND.")

    if so_tien <= 0:
        logger.error(f"Đơn hàng #{ma_don} thất bại: Số tiền không hợp lệ ({so_tien})!")
        return False

    if so_tien > 50_000_000:
        logger.warning(f"Đơn hàng #{ma_don} có giá trị lớn bất thường. Cần xác minh.")

    logger.debug(f"Đang đồng bộ dữ liệu đơn #{ma_don} vào cơ sở dữ liệu...")
    logger.info(f"Đơn hàng #{ma_don} đã hoàn tất thành công.")
    return True


def ham_sinh_loi(logger: logging.Logger) -> None:
    """Minh họa bắt ngoại lệ và ghi log kèm toàn bộ stack trace."""
    try:
        ket_qua = 10 / 0
    except ZeroDivisionError:
        # logger.exception tự động đính kèm traceback mà không cần format thủ công!
        logger.exception("Đã xảy ra lỗi toán học nghiêm trọng khi tính toán!")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 07_01: HỆ THỐNG GHI LOG CHUẨN CÔNG NGHIỆP TRONG PYTHON")
    print("=" * 70)

    # Dùng thư mục tạm để minh họa ghi file log mà không để lại file rác trong dự án
    with tempfile.TemporaryDirectory(prefix="python_logging_demo_") as tmp_dir:
        thu_muc_log = Path(tmp_dir)
        app_logger = thiet_lap_logger("DonHangService", thu_muc_log)
        try:
            print("\n--- 1. MINH HỌA XUẤT NHẬT KÝ VỚI CÁC CẤP ĐỘ KHÁC NHAU ---")
            print("--- INPUT ---: Xử lý 3 kịch bản: Hợp lệ thường, Đơn số tiền âm, Đơn lớn")
            print("--- OUTPUT ---:")

            print("\n[Trường hợp 1: Đơn hợp lệ thông thường]")
            xu_ly_don_hang("DH-001", 1_500_000, app_logger)

            print("\n[Trường hợp 2: Đơn có lỗi số tiền âm]")
            xu_ly_don_hang("DH-002", -500_000, app_logger)

            print("\n[Trường hợp 3: Đơn hàng kích thước lớn kích hoạt WARNING]")
            xu_ly_don_hang("DH-003", 120_000_000, app_logger)

            print("\n--- 2. TỰ ĐỘNG GHI STACK TRACE VỚI LOGGER.EXCEPTION ---")
            ham_sinh_loi(app_logger)

            file_log = thu_muc_log / "ung_dung.log"
            so_dong = len(file_log.read_text(encoding="utf-8").splitlines())
            print(f"\n  📄 Đã ghi {so_dong} dòng log cấp INFO+ vào file tạm (tự dọn khi kết thúc).")
        finally:
            don_dep_logger(app_logger)

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 01_logging_va_debugging.py
Tags: #logging #debugging #handlers #formatters #breakpoint #structured_logs
Cấp độ: Trung cấp đến Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Thay thế hoàn toàn lệnh `print()` thô sơ bằng hệ thống ghi log chuyên nghiệp (`logging`).
2. Nắm vững 5 cấp độ log: DEBUG, INFO, WARNING, ERROR, CRITICAL.
3. Thiết lập Handler, Formatter và xuất log đa kênh (ra Terminal và ghi File xoay vòng).
4. Sử dụng điểm dừng ngắt `breakpoint()` để gỡ lỗi trực tiếp trong quá trình runtime.
"""

import logging
import sys


def thiet_lap_logger(ten_logger: str) -> logging.Logger:
    """Cấu hình logger tùy biến có định dạng timestamp chuẩn ISO."""
    logger = logging.getLogger(ten_logger)
    logger.setLevel(logging.DEBUG)

    # Tránh gắn trùng lặp handler nếu hàm bị gọi nhiều lần
    if not logger.handlers:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)

        dinh_dang = logging.Formatter(
            fmt="%(asctime)s [%(levelname)-8s] (%(name)s): %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        console_handler.setFormatter(dinh_dang)
        logger.addHandler(console_handler)

    return logger


def xu_ly_don_hang(ma_don: str, so_tien: float, logger: logging.Logger) -> bool:
    """Mô phỏng quy trình xử lý đơn hàng có ghi nhận log chi tiết."""
    logger.info(f"Bắt đầu tiếp nhận đơn hàng #{ma_don} với giá trị {so_tien:,.0f} VND.")

    if so_tien <= 0:
        logger.error(f"Đơn hàng #{ma_don} thất bại: Số tiền không hợp lệ ({so_tien})!")
        return False

    if so_tien > 50_000_000:
        logger.warning(f"Đơn hàng #{ma_don} có giá trị lớn bất thường. Cần kích hoạt xác minh thủ công.")

    logger.debug(f"Đang đồng bộ dữ liệu đơn #{ma_don} vào cơ sở dữ liệu...")
    logger.info(f"Đơn hàng #{ma_don} đã hoàn tất thành công.")
    return True


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 07_01: HỆ THỐNG GHI LOG CHUẨN CÔNG NGHIỆP TRONG PYTHON")
    print("=" * 70)

    app_logger = thiet_lap_logger("DonHangService")

    print("\n--- 1. MINH HỌA XUẤT NHẬT KÝ VỚI CÁC CẤP ĐỘ KHÁC NHAU ---")
    print("--- INPUT ---: Xử lý 3 kịch bản: Hợp lệ thường, Đơn số tiền âm, Đơn VIP giá trị lớn")
    print("--- OUTPUT ---:")

    print("\n[Trường hợp 1: Đơn hợp lệ thông thường]")
    xu_ly_don_hang("DH-001", 1_500_000, app_logger)

    print("\n[Trường hợp 2: Đơn có lỗi số tiền âm]")
    xu_ly_don_hang("DH-002", -500_000, app_logger)

    print("\n[Trường hợp 3: Đơn hàng kích thước lớn kích hoạt WARNING]")
    xu_ly_don_hang("DH-003", 120_000_000, app_logger)

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


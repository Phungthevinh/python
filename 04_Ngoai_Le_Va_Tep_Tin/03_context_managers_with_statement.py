"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 03_context_managers_with_statement.py
Tags: #context_manager #with_statement #enter_exit #contextlib #resource_management
Cấp độ: Trung cấp đến Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất câu lệnh `with` trong việc giải phóng tài nguyên tự động (File, Kết nối DB, Lock).
2. Xây dựng Context Manager bằng Lớp với phương thức `__enter__` và `__exit__`.
3. Xây dựng Context Manager gọn nhẹ bằng decorator `@contextlib.contextmanager`.
4. Áp dụng Context Manager đo thời gian thực thi (Performance Timer).
"""

import time
from contextlib import contextmanager
from typing import Generator, Any


class BoDemThoiGian:
    """Context Manager dạng Class dùng để đo đạc thời gian chạy code."""
    def __init__(self, ten_tac_vu: str) -> None:
        self.ten_tac_vu = ten_tac_vu
        self.thoi_gian_bat_dau: float = 0.0

    def __enter__(self) -> "BoDemThoiGian":
        self.thoi_gian_bat_dau = time.perf_counter()
        print(f"  [START] Bắt đầu tác vụ '{self.ten_tac_vu}'...")
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool:
        thoi_gian_chay = (time.perf_counter() - self.thoi_gian_bat_dau) * 1000
        print(f"  [END] Tác vụ '{self.ten_tac_vu}' hoàn tất trong: {thoi_gian_chay:.3f} ms")
        # Trả về False để nếu có ngoại lệ xảy ra trong khối with, ngoại lệ sẽ tiếp tục nổi lên
        return False


@contextmanager
def quan_ly_ket_noi(ten_service: str) -> Generator[str, None, None]:
    """Context Manager dạng hàm sử dụng decorator @contextmanager."""
    print(f"  🔌 Thiết lập kết nối an toàn tới [{ten_service}]...")
    ket_noi_id = f"CONN_ID_{ten_service.upper()}_888"
    try:
        # yield trả quyền kiểm soát vào bên trong khối lệnh `with`
        yield ket_noi_id
    finally:
        # Khối finally được kích hoạt ngay khi thoát khối with
        print(f"  🔒 Đã đóng và ngắt kết nối [{ten_service}] an toàn.")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 04_03: QUẢN LÝ TÀI NGUYÊN VỚI CONTEXT MANAGERS")
    print("=" * 70)

    # 1. Class-based Context Manager
    print("\n--- 1. CONTEXT MANAGER DẠNG CLASS (BỘ ĐẾM THỜI GIAN) ---")
    print("--- INPUT ---: Thực thi vòng lặp tính tổng 1_000_000 số nguyên")
    print("--- OUTPUT ---:")
    with BoDemThoiGian("Tính toán số học lớn"):
        tong = sum(i * 2 for i in range(1_000_000))
    print(f"  Kết quả tính được: {tong:,}")

    # 2. Generator-based Context Manager
    print("\n--- 2. CONTEXT MANAGER DẠNG FUNCTION (@CONTEXTMANAGER) ---")
    print("--- INPUT ---: Mở kết nối dịch vụ Redis Cache")
    print("--- OUTPUT ---:")
    with quan_ly_ket_noi("RedisCache") as conn:
        print(f"     -> Đang thực hiện tác vụ với: {conn}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


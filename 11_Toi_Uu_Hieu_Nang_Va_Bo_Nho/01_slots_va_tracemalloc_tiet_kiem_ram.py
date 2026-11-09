"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 11_Toi_Uu_Hieu_Nang_Va_Bo_Nho
Bài học: 01_slots_va_tracemalloc_tiet_kiem_ram.py
Tags: #memory_optimization #slots #tracemalloc #sys_getsizeof #profiling
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Tối ưu hóa bộ nhớ cho hàng triệu đối tượng với `__slots__` (giảm 50-70% RAM).
2. Sử dụng thư viện chuẩn `tracemalloc` để chụp ảnh bộ nhớ (Memory Snapshot) và tìm rò rỉ RAM.
3. So sánh chi phí lưu trữ giữa đối tượng thông thường có `__dict__` và đối tượng dùng `__slots__`.
"""

import sys
import tracemalloc


# Lớp thông thường: Mỗi đối tượng tạo ra 1 __dict__ nội bộ tiêu tốn RAM
class DiemToaDoThuong:
    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z


# Lớp tối ưu bộ nhớ: Sử dụng __slots__ để cố định thuộc tính, loại bỏ __dict__
class DiemToaDoToiUu:
    __slots__ = ("x", "y", "z")

    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z


def so_sanh_bo_nho_slots(so_luong: int = 100_000) -> None:
    """
    Sử dụng tracemalloc đo đạc dung lượng RAM thực tế khi khởi tạo 100,000 đối tượng.
    """
    print("\n--- 1. ĐO ĐẠC BỘ NHỚ VỚI TRACEMALLOC VÀ __SLOTS__ ---")
    print(f"--- INPUT ---: Khởi tạo {so_luong:,} đối tượng DiemToaDo")

    # 1. Đo DiemToaDoThuong
    tracemalloc.start()
    danh_sach_thuong = [DiemToaDoThuong(1.0, 2.0, 3.0) for _ in range(so_luong)]
    dung_luong_thuong, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    del danh_sach_thuong

    # 2. Đo DiemToaDoToiUu
    tracemalloc.start()
    danh_sach_toi_uu = [DiemToaDoToiUu(1.0, 2.0, 3.0) for _ in range(so_luong)]
    dung_luong_toi_uu, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    del danh_sach_toi_uu

    print("--- OUTPUT ---:")
    print(f"  * Bộ nhớ DiemToaDoThuong: {dung_luong_thuong / (1024*1024):.2f} MB")
    print(f"  * Bộ nhớ DiemToaDoToiUu : {dung_luong_toi_uu / (1024*1024):.2f} MB")
    tiet_kiem = (1 - dung_luong_toi_uu / dung_luong_thuong) * 100
    print(f"  🚀 Tiết kiệm được: {tiet_kiem:.1f}% RAM nhờ __slots__!")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 11_01: TỐI ƯU HÓA BỘ NHỚ RAM VỚI __SLOTS__ VÀ TRACEMALLOC")
    print("=" * 70)
    so_sanh_bo_nho_slots(100_000)
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


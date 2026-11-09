"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 11_Toi_Uu_Hieu_Nang_Va_Bo_Nho
Bài học: 02_bytecode_dis_va_cprofile.py
Tags: #bytecode #dis #cprofile #pstats #jit #profiling #bottlenecks
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. "Mổ xẻ" mã máy ảo Python Bytecode với module `dis` tích hợp sẵn.
2. Hiểu cơ chế Bộ dịch chuyên biệt thích ứng (Specializing Adaptive Interpreter) và JIT trong Python 3.15.
3. Sử dụng `cProfile` và `pstats` để định vị chính xác "nút thắt cổ chai" (Bottlenecks) trong ứng dụng.
"""

import dis
import cProfile
import pstats
import io


# 1. HÀM MẪU ĐỂ DÙNG DIS "MỔ XẺ" BYTECODE
def tinh_bieu_thuc_don_gian(a: int, b: int) -> int:
    x = a * 2
    y = b + 3
    return x + y


# 2. HÀM MÔ PHỎNG NÚT THẮT CỔ CHAI ĐỂ ĐO CPROFILE
def ham_chay_nhanh() -> None:
    _ = [i for i in range(10_000)]


def ham_chay_cham() -> None:
    # Vòng lặp tốn nhiều thời gian
    tong = 0
    for i in range(500_000):
        tong += i


def quy_trinh_tong_hop() -> None:
    ham_chay_nhanh()
    ham_chay_cham()


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 11_02: PHÂN TÍCH BYTECODE VÀ ĐỊNH VỊ NÚT THẮT VỚI CPROFILE")
    print("=" * 70)

    # 1. Bytecode Disassembly
    print("\n--- 1. MỔ XẺ MÃ BYTECODE CỦA HÀM (MODULE DIS) ---")
    print("--- INPUT ---: Hàm tinh_bieu_thuc_don_gian(a, b)")
    print("--- OUTPUT ---: Các chỉ lệnh Bytecode thực tế mà CPython 3.15 thực thi:")
    dis.dis(tinh_bieu_thuc_don_gian)

    # 2. cProfile
    print("\n--- 2. ĐỊNH VỊ NÚT THẮT CỔ CHAI VỚI CPROFILE & PSTATS ---")
    print("--- INPUT ---: Chạy quy_trinh_tong_hop() gồm 1 hàm nhanh và 1 hàm chậm")

    profiler = cProfile.Profile()
    profiler.enable()
    quy_trinh_tong_hop()
    profiler.disable()

    # Xuất thống kê qua pstats
    stream = io.StringIO()
    thong_ke = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
    thong_ke.print_stats(5)

    print("--- OUTPUT ---: Thống kê 5 lời gọi hàm tốn nhiều thời gian nhất:")
    print(stream.getvalue())

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 11_Toi_Uu_Hieu_Nang_Va_Bo_Nho
Bài học: 02_bytecode_dis_va_cprofile.py
Tags: #bytecode #dis #cprofile #pstats #profiling_sampling #tachyon #pep799 #adaptive_interpreter
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. "Mổ xẻ" mã máy ảo Python 3.15 Bytecode với module `dis` (và chế độ `adaptive=True`).
2. Sử dụng `cProfile` / `profiling.tracing` và `pstats` để định vị "nút thắt cổ chai" (Bottlenecks).
3. Làm quen gói `profiling` mới của Python 3.15 (PEP 799), nổi bật là Tachyon (`profiling.sampling`).
"""

import cProfile
import dis
import io
import pstats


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

    # 3. Specializing Adaptive Interpreter & PEP 799 (profiling.sampling - Tachyon)
    print("--- 3. ADAPTIVE INTERPRETER & PROFILING.SAMPLING (TACHYON - PYTHON 3.15) ---")
    for _ in range(100):
        tinh_bieu_thuc_don_gian(10, 20)
    print("  * Đã chạy ấm hàm 100 lần để CPython chuyên biệt hóa lệnh (xem bằng dis.dis(..., adaptive=True)).")
    try:
        import profiling.sampling  # noqa: F401
        import profiling.tracing  # noqa: F401
        print("  * PEP 799 khả dụng: `profiling.tracing` (cProfile) & `profiling.sampling` (Tachyon)")
        print("  * Lệnh Tachyon gợi ý: python -m profiling.sampling run <script.py>")
        print("  * Gắn vào tiến trình đang chạy: python -m profiling.sampling attach <PID>")
    except ImportError:
        print("  * Lưu ý: Gói `profiling.sampling` (Tachyon) yêu cầu Python 3.15+.")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


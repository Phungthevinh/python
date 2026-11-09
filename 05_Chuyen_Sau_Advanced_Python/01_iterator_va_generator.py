"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 01_iterator_va_generator.py
Tags: #iterators #generators #yield #lazy_evaluation #pipelines #memory_efficiency
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu sâu Giao thức lặp (Iteration Protocol): `__iter__()` và `__next__()`.
2. Khái niệm Đánh giá lười (Lazy Evaluation) và từ khóa `yield`.
3. Xây dựng đường ống xử lý luồng dữ liệu lớn (Data Stream Pipeline) với bộ nhớ O(1).
4. Phân biệt Iterable và Iterator.
"""

from typing import Generator, Iterator


class DemNguoc:
    """Tự xây dựng một Iterator chuẩn theo giao thức Iteration Protocol."""
    def __init__(self, bat_dau: int) -> None:
        self.gia_tri = bat_dau

    def __iter__(self) -> "DemNguoc":
        return self

    def __next__(self) -> int:
        if self.gia_tri <= 0:
            raise StopIteration
        hien_tai = self.gia_tri
        self.gia_tri -= 1
        return hien_tai


def day_fibonacci(gioi_han: int) -> Generator[int, None, None]:
    """
    Hàm Generator sinh dãy số Fibonacci vô hạn hoặc có giới hạn.
    Không tốn RAM lưu mảng, chỉ tính toán giá trị tiếp theo khi được yêu cầu.
    """
    a, b = 0, 1
    dem = 0
    while dem < gioi_han:
        yield a
        a, b = b, a + b
        dem += 1


# --- DATA PIPELINE: XÂY DỰNG ĐƯỜNG ỐNG XỬ LÝ DỮ LIỆU LƯỜI ---
def nguon_dong_du_lieu(n: int) -> Generator[int, None, None]:
    """Bước 1: Tạo dòng dữ liệu thô."""
    for i in range(1, n + 1):
        yield i


def loc_so_chan(dong: Iterator[int]) -> Generator[int, None, None]:
    """Bước 2: Lọc số chẵn."""
    for x in dong:
        if x % 2 == 0:
            yield x


def nhan_gap_doi(dong: Iterator[int]) -> Generator[int, None, None]:
    """Bước 3: Nhân đôi giá trị."""
    for x in dong:
        yield x * 2


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_01: ITERATOR VÀ GENERATOR TRONG PYTHON NÂNG CAO")
    print("=" * 70)

    # 1. Custom Iterator
    print("\n--- 1. TỰ TẠO ITERATOR VỚI __ITER__ VÀ __NEXT__ ---")
    print("--- INPUT ---: Bắt đầu đếm ngược từ 3")
    print("--- OUTPUT ---:")
    dem_nguoc = DemNguoc(3)
    for so in dem_nguoc:
        print(f"  * Đếm ngược: {so}")

    # 2. Generator Function
    print("\n--- 2. GENERATOR VỚI TỪ KHÓA YIELD (FIBONACCI) ---")
    print("--- INPUT ---: Yêu cầu sinh 8 số Fibonacci đầu tiên")
    print("--- OUTPUT ---:")
    fibo_gen = day_fibonacci(8)
    ket_qua_fibo = list(fibo_gen)
    print(f"  Dãy số sinh ra: {ket_qua_fibo}")

    # 3. Generator Pipeline
    print("\n--- 3. DATA STREAM PIPELINE (TIẾT KIỆM BỘ NHỚ TUYỆT ĐỐI) ---")
    print("--- INPUT ---: 10 phần tử qua luồng: Sinh số -> Lọc số chẵn -> Nhân đôi")
    print("--- OUTPUT ---:")
    pipe = nhan_gap_doi(loc_so_chan(nguon_dong_du_lieu(10)))
    print(f"  Kết quả cuối cùng qua đường ống: {list(pipe)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


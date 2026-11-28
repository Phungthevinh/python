"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 01_iterator_va_generator.py
Tags: #iterators #generators #yield #yield_from #lazy_evaluation #pipelines #memory
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt rạch ròi Iterable (vật chứa duyệt được) và Iterator (con trỏ duyệt).
2. Hiểu bản chất vòng lặp for: hàm iter(), next() và ngoại lệ StopIteration.
3. Tự xây dựng Custom Iterator qua phương thức __iter__() và __next__().
4. Khám phá Generator và từ khóa yield, yield from (Đánh giá lười - Lazy Evaluation).
5. So sánh trực quan tiêu hao RAM giữa List và Generator (tiết kiệm 99.9% RAM).
6. Xây dựng Data Stream Pipeline xử lý luồng dữ liệu lớn với bộ nhớ O(1).
"""

import sys
from collections.abc import Generator, Iterator


# ==============================================================================
# 1. TỰ TẠO ITERATOR CHUẨN (CUSTOM ITERATOR)
# ==============================================================================
class DemNguoc:
    """
    Tự xây dựng một Iterator chuẩn theo giao thức Iteration Protocol.
    - __iter__(): Trả về chính đối tượng Iterator (self).
    - __next__(): Trả về phần tử tiếp theo, hoặc raise StopIteration khi hết.
    """
    def __init__(self, bat_dau: int) -> None:
        self.gia_tri = bat_dau

    def __iter__(self) -> DemNguoc:
        return self

    def __next__(self) -> int:
        if self.gia_tri <= 0:
            raise StopIteration
        hien_tai = self.gia_tri
        self.gia_tri -= 1
        return hien_tai


# ==============================================================================
# 2. GENERATOR VỚI TỪ KHÓA YIELD VÀ YIELD FROM
# ==============================================================================
def day_fibonacci(gioi_han: int) -> Generator[int, None, None]:
    """
    Generator sinh số Fibonacci theo nhu cầu (Lazy Evaluation).
    Khi gặp yield, hàm tạm dừng (pause), lưu trạng thái và trả giá trị ra ngoài.
    Lần gọi next() tiếp theo, hàm thức dậy chạy tiếp từ vị trí tạm dừng!
    """
    a, b = 0, 1
    dem = 0
    while dem < gioi_han:
        yield a
        a, b = b, a + b
        dem += 1


def ghep_nguon_du_lieu(*cac_nguon: list[int]) -> Generator[int, None, None]:
    """
    Minh họa từ khóa yield from (uỷ quyền sinh dữ liệu cho generator/iterable con).
    Thay vì viết:
        for ds in cac_nguon:
            for item in ds:
                yield item
    Ta chỉ cần viết:
        for ds in cac_nguon:
            yield from ds
    """
    for ds in cac_nguon:
        yield from ds


# ==============================================================================
# 3. DATA PIPELINE: XÂY DỰNG ĐƯỜNG ỐNG XỬ LÝ DỮ LIỆU LƯỜI (O(1) RAM)
# ==============================================================================
def nguon_dong_du_lieu(n: int) -> Generator[int, None, None]:
    """Bước 1: Tạo dòng dữ liệu thô từng số một."""
    for i in range(1, n + 1):
        yield i


def loc_so_chan(dong: Iterator[int]) -> Generator[int, None, None]:
    """Bước 2: Lọc các số chẵn."""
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

    # -------------------------------------------------------------------------
    # Phần 1: Bản chất vòng lặp for & Iterator Protocol
    # -------------------------------------------------------------------------
    print("\n--- 1. BẢN CHẤT VÒNG LẶP FOR: ITER(), NEXT() VÀ STOPITERATION ---")
    trai_cay = ["Táo", "Chuối", "Cam"]
    print(f"--- INPUT ---: Danh sách ban đầu: {trai_cay}")
    print("--- OUTPUT ---: Mô phỏng cách vòng lặp for chạy thủ công bên dưới:")
    con_tro = iter(trai_cay)  # Lấy Iterator từ Iterable
    while True:
        try:
            qua = next(con_tro)
            print(f"  * Lấy phần tử: {qua}")
        except StopIteration:
            print("  -> Bắt được StopIteration: Kết thúc duyệt an toàn!")
            break

    # -------------------------------------------------------------------------
    # Phần 2: Custom Iterator
    # -------------------------------------------------------------------------
    print("\n--- 2. TỰ TẠO ITERATOR VỚI __ITER__ VÀ __NEXT__ ---")
    print("--- INPUT ---: Bắt đầu đếm ngược từ 3")
    print("--- OUTPUT ---:")
    dem_nguoc = DemNguoc(3)
    for so in dem_nguoc:
        print(f"  * Đếm ngược: {so}")

    # -------------------------------------------------------------------------
    # Phần 3: So sánh RAM giữa List và Generator (1 triệu phần tử)
    # -------------------------------------------------------------------------
    print("\n--- 3. SO SÁNH TIÊU THỤ RAM GIỮA LIST VÀ GENERATOR ---")
    n = 1_000_000
    print(f"--- INPUT ---: Tạo 1 dãy số nguyên từ 0 đến {n - 1:,}")
    list_so = [i for i in range(n)]
    gen_so = (i for i in range(n))  # Generator expression

    ram_list = sys.getsizeof(list_so)
    ram_gen = sys.getsizeof(gen_so)
    print("--- OUTPUT ---:")
    print(f"  * Kích thước List      : {ram_list:>10,} bytes (~{ram_list / (1024*1024):.2f} MB)")
    print(f"  * Kích thước Generator : {ram_gen:>10,} bytes (~{ram_gen / 1024:.2f} KB)")
    print(f"  => Generator tiết kiệm hơn {ram_list // ram_gen:,} lần bộ nhớ RAM!")

    # -------------------------------------------------------------------------
    # Phần 4: Generator Function (Fibonacci & yield from)
    # -------------------------------------------------------------------------
    print("\n--- 4. GENERATOR VỚI YIELD VÀ YIELD FROM ---")
    print("--- INPUT ---: Yêu cầu 8 số Fibonacci đầu tiên")
    fibo_gen = day_fibonacci(8)
    print(f"--- OUTPUT ---: Dãy Fibonacci: {list(fibo_gen)}")

    print("\nMinh họa yield from ghép 2 danh sách:")
    ds_ghep = list(ghep_nguon_du_lieu([10, 20], [30, 40, 50]))
    print(f"  * Kết quả ghép luồng: {ds_ghep}")

    # -------------------------------------------------------------------------
    # Phần 5: Generator Pipeline xử lý luồng O(1)
    # -------------------------------------------------------------------------
    print("\n--- 5. DATA STREAM PIPELINE (BỘ NHỚ O(1)) ---")
    print("--- INPUT ---: 10 phần tử qua luồng: Sinh số -> Lọc số chẵn -> Nhân đôi")
    pipe = nhan_gap_doi(loc_so_chan(nguon_dong_du_lieu(10)))
    print(f"--- OUTPUT ---: Kết quả qua đường ống: {list(pipe)}")

    # -------------------------------------------------------------------------
    # Phần 6: Lưu ý Iterator bị kiệt sức (Exhaustion)
    # -------------------------------------------------------------------------
    print("\n--- 6. LƯU Ý KINH ĐIỂN: ITERATOR BỊ 'KIỆT SỨC' SAU KHI DUYỆT ---")
    gen_demo = (x * 10 for x in [1, 2, 3])
    print(f"  * Duyệt lần 1: {list(gen_demo)}")
    print(f"  * Duyệt lần 2: {list(gen_demo)}  <-- Đã rỗng! Muốn duyệt lại phải tạo mới!")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 03_comprehensions_list_dict_set.py
Tags: #comprehensions #list_comp #dict_comp #set_comp #generator_expr
Cấp độ: Toàn diện
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Viết code "Pythonic" ngắn gọn, tối ưu tốc độ bằng Comprehensions.
2. Nắm vững bí quyết: `if ... else` bên trái (Ternary) vs `if` lọc bên phải.
3. Làm chủ Dict Comprehension và Set Comprehension.
4. Làm phẳng ma trận 2D bằng Nested List Comprehensions.
5. So sánh bộ nhớ RAM: List Comprehension vs Generator Expression.
"""

import sys


def demo_comprehensions() -> None:
    print("\n--- 1. LIST, DICT VÀ SET COMPREHENSIONS ---")
    so_nguyen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    chuoi_ten = ["nguyen van an", "tran thi binh", "le hoang cuong"]

    print(f"so_nguyen = {so_nguyen}")
    print(f"chuoi_ten = {chuoi_ten}")

    # 1. List Comp với IF lọc bên phải (chỉ lấy số chẵn)
    binh_phuong_chan = [x**2 for x in so_nguyen if x % 2 == 0]
    print(f"Lọc số chẵn và bình phương (if bên phải)  : {binh_phuong_chan}")

    # 2. List Comp với IF-ELSE toán tử 3 ngôi bên trái (chẵn giữ nguyên, lẻ đổi thành -1)
    chan_le_doi_xung = [x if x % 2 == 0 else -1 for x in so_nguyen]
    print(f"Toán tử 3 ngôi (if-else bên trái)         : {chan_le_doi_xung}")

    # 3. Dict Comp: Đếm độ dài từng tên chuẩn hóa in hoa
    do_dai_ten = {ten.title(): len(ten) for ten in chuoi_ten}
    print(f"Từ điển tên -> độ dài (Dict Comp)         : {do_dai_ten}")

    # 4. Set Comp: Thu gom tập hợp các phần dư khi chia cho 3 (tự động khử trùng)
    tap_phan_du = {x % 3 for x in so_nguyen}
    print(f"Tập hợp các phần dư chia 3 (Set Comp)     : {tap_phan_du}")


def demo_ma_tran_va_generator_memory() -> None:
    print("\n--- 2. LÀM PHẲNG MA TRẬN VÀ HIỆU QUẢ BỘ NHỚ ---")
    ma_tran = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("Ma trận gốc 3x3:")
    for hang in ma_tran:
        print(f"   {hang}")

    # Làm phẳng (Flatten) ma trận
    ma_tran_phang = [gia_tri for hang in ma_tran for gia_tri in hang]
    print(f"Làm phẳng ma trận 2D thành 1D: {ma_tran_phang}")

    # PEP 798 (Python 3.15+): Unpacking trực tiếp trong Comprehension (* và **)
    ma_tran_phang_315 = [*hang for hang in ma_tran]
    gop_dict_315 = {**d for d in ({"a": 1}, {"b": 2}, {"c": 3})}
    print(f"Làm phẳng với PEP 798 (*hang): {ma_tran_phang_315}")
    print(f"Gộp dict với PEP 798 (**d)   : {gop_dict_315}")

    # So sánh bộ nhớ: List Comprehension vs Generator Expression
    n = 1_000_000
    list_comp = [x for x in range(n)]
    gen_expr = (x for x in range(n))

    dung_luong_list = sys.getsizeof(list_comp)
    dung_luong_gen = sys.getsizeof(gen_expr)

    print(f"\nSo sánh tiêu hao RAM với {n:,} phần tử:")
    print(f"  * List Comprehension: {dung_luong_list:>10,} bytes (Chiếm trọn vẹn RAM ngay lập tức)")
    print(f"  * Generator Expr    : {dung_luong_gen:>10,} bytes (Chỉ lưu trạng thái lười)")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_03: COMPREHENSIONS TOÀN DIỆN TRONG PYTHON")
    print("=" * 70)
    demo_comprehensions()
    demo_ma_tran_va_generator_memory()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

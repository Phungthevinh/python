"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 03_comprehensions_list_dict_set.py
Tags: #comprehensions #list_comp #dict_comp #set_comp #generator_expr
Cấp độ: Cơ bản đến Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Viết mã nguồn mang phong cách "Pythonic" ngắn gọn, tối ưu tốc độ bằng Comprehensions.
2. Áp dụng biến đổi (Map) và lọc điều kiện (Filter) trong List/Dict/Set Comprehension.
3. Làm phẳng ma trận 2D bằng Nested List Comprehensions.
4. Phân biệt List Comprehension (lưu toàn bộ vào RAM) và Generator Expression (tính toán lười).
"""

import sys


def demo_comprehensions() -> None:
    """
    Minh họa biến đổi dữ liệu trên List, Dict và Set Comprehensions.
    """
    print("\n--- 1. LIST, DICT VÀ SET COMPREHENSIONS ---")
    
    # Input
    so_nguyen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    chuoi_ten = ["nguyen van an", "tran thi binh", "le hoang cuong"]

    print("--- INPUT ---")
    print(f"so_nguyen = {so_nguyen}")
    print(f"chuoi_ten = {chuoi_ten}")

    print("--- OUTPUT ---")
    # 1. List Comp: Lọc số chẵn và bình phương
    binh_phuong_chan = [x**2 for x in so_nguyen if x % 2 == 0]
    print(f"Bình phương các số chẵn (List Comp): {binh_phuong_chan}")

    # 2. Dict Comp: Đếm độ dài từng tên chuẩn hóa in hoa
    do_dai_ten = {ten.title(): len(ten) for ten in chuoi_ten}
    print(f"Từ điển tên -> độ dài (Dict Comp) : {do_dai_ten}")

    # 3. Set Comp: Thu gom tập hợp các phần dư khi chia cho 3
    tap_phan_du = {x % 3 for x in so_nguyen}
    print(f"Tập hợp các phần dư chia 3 (Set Comp): {tap_phan_du}")


def demo_ma_tran_va_generator_memory() -> None:
    """
    Minh họa Nested Comprehension và so sánh mức tiêu hao bộ nhớ RAM.
    """
    print("\n--- 2. LÀM PHẲNG MA TRẬN VÀ HIỆU QUẢ BỘ NHỚ ---")
    
    # Input ma trận 2 chiều
    ma_tran = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("--- INPUT ---")
    print("Ma trận 3x3:")
    for hang in ma_tran:
        print(f"   {hang}")

    print("--- OUTPUT ---")
    # Làm phẳng (Flatten) ma trận
    ma_tran_phang = [gia_tri for hang in ma_tran for gia_tri in hang]
    print(f"Làm phẳng ma trận 2D thành 1D: {ma_tran_phang}")

    # So sánh bộ nhớ: List Comprehension vs Generator Expression
    n = 1_000_000
    list_comp = [x for x in range(n)]
    gen_expr = (x for x in range(n))

    dung_luong_list = sys.getsizeof(list_comp)
    dung_luong_gen = sys.getsizeof(gen_expr)

    print(f"\nSo sánh RAM với {n:,} phần tử:")
    print(f"  * List Comprehension: {dung_luong_list:>10,} bytes (Chiếm dụng ngay lập tức)")
    print(f"  * Generator Expr    : {dung_luong_gen:>10,} bytes (Chỉ lưu trạng thái con trỏ)")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_03: COMPREHENSIONS TRONG PYTHON")
    print("=" * 70)
    demo_comprehensions()
    demo_ma_tran_va_generator_memory()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


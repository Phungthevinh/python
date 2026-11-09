"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 03_he_thong_typing_hien_dai_315.py
Tags: #typing #pep695 #pep649 #pep749 #generics #type_statement #annotationlib
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Làm chủ cú pháp Type Alias mới với từ khóa `type` (PEP 695).
2. Xây dựng Generic Class và Generic Function không cần kế thừa `typing.Generic`.
3. Khám phá cơ chế Deferred Evaluation of Annotations (PEP 649 / PEP 749).
4. Sử dụng module `annotationlib` được chuẩn hóa trong Python 3.14 - 3.15.
"""

import sys
from typing import Literal

# 1. PEP 695: CÚ PHÁP ĐỊNH NGHĨA KIỂU DỮ LIỆU HIỆN ĐẠI
type MaTran[T] = list[list[T]]
type TrangThai = Literal["PENDING", "SUCCESS", "FAILED"]


# 2. GENERIC CLASS HIỆN ĐẠI
class NganXep[T]:
    """Cấu trúc Stack hỗ trợ kiểu Generic thuần túy theo chuẩn PEP 695."""
    def __init__(self) -> None:
        self._items: list[T] = []

    def day_vao(self, item: T) -> None:
        self._items.append(item)

    def lay_ra(self) -> T:
        if not self._items:
            raise IndexError("Ngăn xếp đang rỗng!")
        return self._items.pop()

    def xem_dinh(self) -> T | None:
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        return len(self._items)


# 3. GENERIC FUNCTION VỚI BOUND TYPE
def hop_nhat_cap[T, U](a: T, b: U) -> tuple[T, U]:
    """Ghép đôi 2 giá trị với kiểu độc lập."""
    return (a, b)


def kiem_tra_annotations_315() -> None:
    """
    Minh họa cơ chế Deferred Evaluation of Annotations.
    Trong Python 3.14 - 3.15, các annotations được giữ dưới dạng code object
    hoặc hàm đánh giá hoãn lại, giúp import module nhanh gấp nhiều lần.
    """
    print("\n--- 3. CƠ CHẾ ANNOTATION HIỆN ĐẠI PYTHON 3.15 ---")
    print(f"Phiên bản runtime: {sys.version.split()[0]}")
    
    # Kiểm tra sự tồn tại của module annotationlib (chuẩn mới 3.14+)
    try:
        import annotationlib
        print("  -> Đã tìm thấy module 'annotationlib' (Chuẩn mới Python 3.14+).")
        # Kiểm tra xem hàm có annotations
        ann = annotationlib.get_annotations(hop_nhat_cap)
        print(f"  -> Annotations của hàm hop_nhat_cap: {ann}")
    except ImportError:
        print("  -> Đang dùng cơ chế annotations truyền thống __annotations__.")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_03: HỆ THỐNG GÕ TĨNH (TYPING) HIỆN ĐẠI TRÊN PYTHON 3.15")
    print("=" * 70)

    # 1. Generic Stack
    print("\n--- 1. CẤU TRÚC NGĂN XẾP GENERIC NGANXEP[T] ---")
    stack_chuoi: NganXep[str] = NganXep()
    print("--- INPUT ---: Đẩy vào các chuỗi: 'A', 'B', 'C'")
    stack_chuoi.day_vao("A")
    stack_chuoi.day_vao("B")
    stack_chuoi.day_vao("C")

    print("--- OUTPUT ---:")
    print(f"  * Số phần tử: {len(stack_chuoi)}")
    print(f"  * Phần tử trên đỉnh: {stack_chuoi.xem_dinh()}")
    print(f"  * Lấy ra (Pop): {stack_chuoi.lay_ra()}")
    print(f"  * Đỉnh mới sau khi Pop: {stack_chuoi.xem_dinh()}")

    # 2. Generic Pair
    print("\n--- 2. GHÉP CẶP GENERIC HOP_NHAT_CAP[T, U] ---")
    print("--- INPUT ---: Ghép (id=101, ten='Máy tính xách tay')")
    cap = hop_nhat_cap(101, "Máy tính xách tay")
    print(f"--- OUTPUT ---: {cap} | Kiểu phần tử: ({type(cap[0]).__name__}, {type(cap[1]).__name__})")

    # 3. Annotations
    kiem_tra_annotations_315()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


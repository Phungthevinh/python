"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 05_Chuyen_Sau_Advanced_Python
Bài học: 03_he_thong_typing_hien_dai_315.py
Tags: #typing #pep695 #pep649 #pep749 #generics #protocols #type_statement #annotationlib
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Nắm vững cú pháp Union hiện đại (A | B) và Optional (A | None).
2. Hiểu bản chất Duck Typing có kiểm tra tĩnh với Protocol (Structural Subtyping).
3. Làm chủ cú pháp Type Alias mới với từ khóa `type` (PEP 695).
4. Xây dựng Generic Class và Generic Function không cần kế thừa `typing.Generic`.
5. Khám phá cơ chế Deferred Evaluation of Annotations (PEP 649 / PEP 749).
6. Sử dụng module `annotationlib` chuẩn mới trong Python 3.14 - 3.15.
"""

import sys
from typing import Literal, Protocol, TypedDict, TypeForm, disjoint_base, runtime_checkable

# ==============================================================================
# 1. CÚ PHÁP ĐỊNH NGHĨA KIỂU DỮ LIỆU HIỆN ĐẠI (PEP 695)
# ==============================================================================
# Định nghĩa Type Alias ngắn gọn bằng từ khóa `type`:
type MaDinhDanh = int | str
type ToaDo2D = tuple[float, float]
type TrangThaiDon = Literal["PENDING", "SHIPPED", "DELIVERED", "CANCELLED"]


# ==============================================================================
# 2. STRUCTURAL SUBTYPING VỚI PROTOCOL (DUCK TYPING CÓ TYPE CHECK)
# ==============================================================================
@runtime_checkable
class CoDienTich(Protocol):
    """
    Protocol kiểm tra cấu trúc (Duck Typing):
    Bất kỳ đối tượng nào có phương thức `tinh_dien_tich() -> float`
    đều tự động thỏa mãn CoDienTich mà KHÔNG CẦN kế thừa từ nó!
    """
    def tinh_dien_tich(self) -> float:
        ...


class HinhTron:
    def __init__(self, ban_kinh: float) -> None:
        self.ban_kinh = ban_kinh

    def tinh_dien_tich(self) -> float:
        import math
        return math.pi * (self.ban_kinh ** 2)


class HinhVuong:
    def __init__(self, canh: float) -> None:
        self.canh = canh

    def tinh_dien_tich(self) -> float:
        return self.canh * self.canh


def in_dien_tich(hinh: CoDienTich) -> float:
    """Hàm nhận bất kỳ đối tượng nào tuân theo Protocol CoDienTich."""
    return hinh.tinh_dien_tich()


# ==============================================================================
# 3. GENERIC CLASS & FUNCTION CHUẨN PEP 695 (PYTHON 3.12+)
# ==============================================================================
class NganXep[T]:
    """Cấu trúc Stack Generic thuần túy theo chuẩn PEP 695."""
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


def hop_nhat_cap[T, U](a: T, b: U) -> tuple[T, U]:
    """Ghép đôi 2 giá trị thuộc 2 kiểu độc lập bất kỳ."""
    return (a, b)


# ==============================================================================
# 4. TRUY XUẤT ANNOTATIONS VỚI ANNOTATIONLIB (PYTHON 3.14 - 3.15)
# ==============================================================================
def xu_ly_nut(node: NutChuaDinhNghia) -> None:  # type: ignore[name-defined]
    """Minh họa Forward Reference không cần ngoặc kép nhờ PEP 649/749."""
    _ = node


def kiem_tra_annotations_315() -> None:
    """
    Minh họa cơ chế Deferred Evaluation of Annotations (PEP 649 / PEP 749)
    và module chuẩn `annotationlib` trên Python 3.14 - 3.15.
    """
    print("\n--- 5. CƠ CHẾ ANNOTATION HIỆN ĐẠI PYTHON 3.15 (PEP 649/749) ---")
    print(f"Phiên bản runtime: {sys.version.split()[0]}")

    import annotationlib

    print("  -> Format.VALUE     :", annotationlib.get_annotations(hop_nhat_cap, format=annotationlib.Format.VALUE))
    print("  -> Format.STRING    :", annotationlib.get_annotations(hop_nhat_cap, format=annotationlib.Format.STRING))
    print("  -> Format.FORWARDREF:", annotationlib.get_annotations(xu_ly_nut, format=annotationlib.Format.FORWARDREF))


# ==============================================================================
# 5. TÍNH NĂNG TYPING MỚI TRONG PYTHON 3.15 (PEP 728, PEP 747, PEP 800)
# ==============================================================================
class CauHinhMoRong(TypedDict, extra_items=int):
    """PEP 728: TypedDict quy định kiểu cho các extra items."""
    ten: str


def nhan_type_form[T](bieu_thuc_kieu: TypeForm[T]) -> TypeForm[T]:
    """PEP 747: TypeForm cho phép truyền biểu thức kiểu như `int | str`."""
    return bieu_thuc_kieu


@disjoint_base
class CoSoDocLap:
    """PEP 800: Đánh dấu lớp cơ sở rời nhau trong hệ thống kiểu."""
    pass


def demo_typing_moi_315() -> None:
    print("\n--- 6. TÍNH NĂNG TYPING MỚI PYTHON 3.15 (PEP 728, PEP 747, PEP 800) ---")
    cfg: CauHinhMoRong = {"ten": "api", "timeout": 30, "retries": 3}
    print(f"  -> PEP 728 TypedDict(extra_items=int): {cfg}")
    print(f"  -> PEP 747 TypeForm(int | None)      : {nhan_type_form(int | None)}")
    print(f"  -> PEP 800 @disjoint_base            : {CoSoDocLap.__name__} đã đăng ký thành công")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 05_03: HỆ THỐNG GÕ TĨNH (TYPING) HIỆN ĐẠI TRÊN PYTHON 3.15")
    print("=" * 70)

    # 1. Type Aliases
    print("\n--- 1. TYPE ALIASES & UNION HIỆN ĐẠI ---")
    ma_nv: MaDinhDanh = "NV-2026-88"
    trang_thai: TrangThaiDon = "SHIPPED"
    print(f"--- INPUT ---: Mã: '{ma_nv}', Trạng thái: '{trang_thai}'")
    print(f"--- OUTPUT ---: Kiểu mã: {type(ma_nv).__name__}, Trạng thái đơn: {trang_thai}")

    # 2. Protocol Duck Typing
    print("\n--- 2. PROTOCOL (STRUCTURAL SUBTYPING) ---")
    tron = HinhTron(3.0)
    vuong = HinhVuong(4.0)
    print("--- INPUT ---: Hình tròn (r=3.0) và Hình vuông (c=4.0) không hề kế thừa chung lớp cha")
    print("--- OUTPUT ---:")
    print(f"  * Diện tích hình tròn: {in_dien_tich(tron):.2f}")
    print(f"  * Diện tích hình vuông: {in_dien_tich(vuong):.2f}")
    print(f"  * Hình tròn thỏa mãn CoDienTich? {isinstance(tron, CoDienTich)}")

    # 3. Generic Stack
    print("\n--- 3. CẤU TRÚC NGĂN XẾP GENERIC NGANXEP[T] (PEP 695) ---")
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

    # 4. Generic Pair & Annotations
    print("\n--- 4. GHÉP CẶP GENERIC HOP_NHAT_CAP[T, U] ---")
    print("--- INPUT ---: Ghép (id=101, ten='Máy tính xách tay')")
    cap = hop_nhat_cap(101, "Máy tính xách tay")
    print(f"--- OUTPUT ---: {cap} | Kiểu phần tử: ({type(cap[0]).__name__}, {type(cap[1]).__name__})")

    kiem_tra_annotations_315()
    demo_typing_moi_315()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

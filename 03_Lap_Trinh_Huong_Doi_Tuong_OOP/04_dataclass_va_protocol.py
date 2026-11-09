"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 04_dataclass_va_protocol.py
Tags: #dataclass #protocol #duck_typing #structural_subtyping #pep544 #typing
Cấp độ: Trung cấp đến Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng `@dataclass` để viết code ngắn gọn, tự động tạo __init__, __repr__, __eq__.
2. Tùy biến dataclass nâng cao: `frozen=True`, `order=True`, `field(default_factory=...)`.
3. Làm chủ `typing.Protocol` (PEP 544) để tạo giao diện tĩnh (Static Duck Typing).
4. Phân biệt Kế thừa danh nghĩa (Nominal Subtyping) và Tương thích cấu trúc (Structural Subtyping).
"""

from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable


# 1. DATACLASS NÂNG CAO
@dataclass(order=True, frozen=True)
class SanPham:
    # Thuộc tính sắp xếp dựa vào sort_index
    sort_index: float = field(init=False, repr=False)
    ten: str
    gia: float
    the_loai: str = "Chung"

    def __post_init__(self) -> None:
        # Trong dataclass frozen=True, gán giá trị biến khởi tạo qua object.__setattr__
        object.__setattr__(self, "sort_index", self.gia)


# 2. PROTOCOL: STRUCTURAL SUBTYPING
@runtime_checkable
class PhatAmThanh(Protocol):
    """Protocol đóng vai trò như một Interface. Bất kỳ lớp nào có hàm phat() đều thỏa mãn."""
    def phat(self) -> str:
        ...


class LoaBluetooth:
    def phat(self) -> str:
        return "Loa Bluetooth: 🎵 Đang phát nhạc chất lượng cao stereo..."


class CoiBaoDong:
    def phat(self) -> str:
        return "Còi báo động: 🚨 Bíp bíp bíp! Cảnh báo nguy hiểm!"


def kich_hoat_thiet_bi(thiet_bi: PhatAmThanh) -> str:
    """Hàm chỉ yêu cầu đối tượng tuân thủ giao thức PhatAmThanh."""
    return thiet_bi.phat()


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_04: DATACLASS VÀ PROTOCOL TRONG PYTHON HIỆN ĐẠI")
    print("=" * 70)

    # 1. Demo Dataclass
    print("\n--- 1. DATACLASS SẮP XẾP VÀ BẤT BIẾN (FROZEN) ---")
    sp1 = SanPham("Bàn phím cơ", 150.0, "Phụ kiện")
    sp2 = SanPham("Chuột Gaming", 80.0, "Phụ kiện")
    sp3 = SanPham("Tai nghe Hi-Res", 250.0, "Âm thanh")

    print("--- INPUT ---")
    print(f"sp1: {sp1}")
    print(f"sp2: {sp2}")
    print(f"sp3: {sp3}")

    print("--- OUTPUT ---")
    danh_sach_sp = [sp1, sp2, sp3]
    danh_sach_da_sap_xep = sorted(danh_sach_sp)
    print("Danh sách sau khi sắp xếp tự động theo giá tiền (order=True):")
    for sp in danh_sach_da_sap_xep:
        print(f"  * {sp.ten:<18} : ${sp.gia}")

    # 2. Demo Protocol
    print("\n--- 2. PROTOCOL (STRUCTURAL DUCK TYPING) ---")
    loa = LoaBluetooth()
    coi = CoiBaoDong()

    print("--- INPUT ---: Kiểm tra isinstance với @runtime_checkable Protocol")
    print("--- OUTPUT ---:")
    print(f"  * LoaBluetooth là PhatAmThanh: {isinstance(loa, PhatAmThanh)}")
    print(f"  * CoiBaoDong là PhatAmThanh : {isinstance(coi, PhatAmThanh)}")
    print(f"  * Kích hoạt loa: {kich_hoat_thiet_bi(loa)}")
    print(f"  * Kích hoạt còi: {kich_hoat_thiet_bi(coi)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


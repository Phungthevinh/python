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

from dataclasses import dataclass, field, asdict, astuple, replace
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


@dataclass
class GioHang:
    """Minh họa default_factory tránh lỗi mutable default trap."""
    chu_so_huu: str
    danh_sach_mon: list[str] = field(default_factory=list)
    tags: set[str] = field(default_factory=set)


@dataclass(frozen=True, slots=True, kw_only=True)
class CauHinh:
    """Dataclass tối ưu RAM (slots=True), chỉ nhận keyword (kw_only=True) và dùng frozendict (Python 3.15)."""
    host: str
    port: int = 8080
    meta: frozendict[str, str] = frozendict({"env": "prod"})


@dataclass
class TreeNode:
    """Self-referencing dataclass không cần dấu nháy nhờ Deferred Annotations (PEP 649/749)."""
    gia_tri: int
    cha: TreeNode | None = None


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
        print(f"  * {sp.ten:<18} : {sp.gia} USD")

    # Demo asdict, default_factory, slots/kw_only, replace và deferred annotations
    print("\n--- 1.2. DEFAULT_FACTORY, SLOTS/KW_ONLY, REPLACE & DEFERRED ANNOTATIONS ---")
    gio1 = GioHang("Nguyễn Văn An")
    gio1.danh_sach_mon.append("Laptop ThinkPad")
    gio1.tags.add("VIP")

    gio2 = GioHang("Trần Thị Bình")  # Không bị dính chung list với gio1!
    print(f"  * Gio 1: {asdict(gio1)}")
    print(f"  * Gio 2 (list rỗng độc lập): {asdict(gio2)}")
    print(f"  * Chuyển sp1 sang tuple: {astuple(sp1)}")

    cfg1 = CauHinh(host="localhost")
    cfg2 = replace(cfg1, port=9000)
    print(f"  * CauHinh gốc -> replace(port=9000): {cfg2}")

    goc = TreeNode(1)
    con = TreeNode(2, cha=goc)
    print(f"  * TreeNode tự tham chiếu (PEP 649/749): {con}")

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


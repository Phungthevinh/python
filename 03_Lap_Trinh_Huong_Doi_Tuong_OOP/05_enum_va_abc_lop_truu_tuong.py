"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 05_enum_va_abc_lop_truu_tuong.py
Tags: #enum #intenum #strenum #flag #abc #abstractmethod
Cấp độ: Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Dùng Enum để thay các "con số/chữ ma thuật" bằng tên gọi dễ hiểu.
2. Biết khi nào dùng IntEnum, StrEnum, Flag, auto().
3. Dùng abc.ABC + @abstractmethod để ép lớp con phải viết đủ các hàm bắt buộc.
"""

from abc import ABC, abstractmethod
from enum import Enum, IntEnum, StrEnum, Flag, auto, unique


# ---------------------------------------------------------------- PHẦN 1: Enum
@unique
class TrangThaiDon(Enum):
    """Trạng thái đơn hàng - dùng @unique để cấm tuyệt đối giá trị trùng nhau."""
    CHO_XAC_NHAN = 1
    DANG_GIAO = 2
    DA_GIAO = 3


class Thu(IntEnum):
    """IntEnum: vừa là Enum vừa là số nguyên thật, so sánh được với int."""
    HAI = 2
    BA = 3
    TU = 4


class MauSac(StrEnum):
    """StrEnum: vừa là Enum vừa là chuỗi thật."""
    DO = "do"
    XANH = "xanh"


class Ngay(Enum):
    """auto() tự đánh số 1, 2, 3... cho bạn đỡ phải gõ."""
    SANG = auto()
    TRUA = auto()
    TOI = auto()


class Quyen(Flag):
    """Flag: các giá trị gộp lại được bằng dấu |."""
    DOC = auto()
    GHI = auto()
    XOA = auto()


def phan_1_enum_co_ban():
    print("\n[PHẦN 1: ENUM, INTENUM, STRENUM, AUTO]")
    tt = TrangThaiDon.DANG_GIAO
    print(f"  * tt            : {tt}")
    print(f"  * tt.name       : {tt.name}")
    print(f"  * tt.value      : {tt.value}")
    print(f"  * Tra từ số 3   : {TrangThaiDon(3)}")
    print(f"  * tt is DANG_GIAO: {tt is TrangThaiDon.DANG_GIAO}")
    print(f"  * Duyệt         : {[t.name for t in TrangThaiDon]}")
    print(f"  * Thu.BA == 3   : {Thu.BA == 3}")
    print(f"  * Thu.BA + 1    : {Thu.BA + 1}")
    print(f"  * TrangThaiDon.DA_GIAO == 3: {TrangThaiDon.DA_GIAO == 3}")
    print(f"  * MauSac.DO == 'do': {MauSac.DO == 'do'}")
    print(f"  * MauSac.DO.upper(): {MauSac.DO.upper()}")
    print(f"  * auto()        : {[(n.name, n.value) for n in Ngay]}")


def phan_2_flag():
    print("\n[PHẦN 2: FLAG - GỘP QUYỀN BẰNG DẤU |]")
    quyen_user = Quyen.DOC | Quyen.GHI
    print(f"  * quyen_user      : {quyen_user}")
    print(f"  * Có quyền DOC?   : {Quyen.DOC in quyen_user}")
    print(f"  * Có quyền XOA?   : {Quyen.XOA in quyen_user}")
    print(f"  * Bỏ quyền GHI    : {quyen_user & ~Quyen.GHI}")


# ---------------------------------------------------------------- PHẦN 3: ABC
class PhuongThucThanhToan(ABC):
    """Bản thiết kế chung: mọi cách thanh toán PHẢI có thuộc tính tên và hàm thanh_toan."""

    @property
    @abstractmethod
    def ten_phuong_thuc(self) -> str:
        """Thuộc tính trừu tượng: lớp con bắt buộc phải cung cấp tên."""
        pass

    @abstractmethod
    def thanh_toan(self, so_tien: int) -> str:
        """Lớp con bắt buộc tự viết."""

    def in_hoa_don(self, so_tien: int) -> str:
        """Hàm thường: dùng chung, lớp con được dùng miễn phí."""
        return f"HÓA ĐƠN [{self.ten_phuong_thuc}]: {self.thanh_toan(so_tien)}"


class TienMat(PhuongThucThanhToan):
    @property
    def ten_phuong_thuc(self) -> str:
        return "Tiền Mặt"

    def thanh_toan(self, so_tien: int) -> str:
        return f"Trả tiền mặt {so_tien:,}đ"


class TheNganHang(PhuongThucThanhToan):
    def __init__(self, so_the: str):
        self.so_the = so_the

    @property
    def ten_phuong_thuc(self) -> str:
        return "Thẻ Ngân Hàng"

    def thanh_toan(self, so_tien: int) -> str:
        return f"Quẹt thẻ ***{self.so_the[-4:]} số tiền {so_tien:,}đ"


class ViThieHam(PhuongThucThanhToan):
    """Quên viết thanh_toan -> không tạo được đối tượng."""


def phan_3_thuc_te():
    print("\n[PHẦN 3: VÍ DỤ THỰC TẾ - ĐƠN HÀNG + THANH TOÁN]")
    print("--- INPUT ---")
    so_tien = 1500000
    print(f"  * Số tiền: {so_tien}, trạng thái: {TrangThaiDon.CHO_XAC_NHAN.name}")
    print("--- OUTPUT ---")
    for cach in (TienMat(), TheNganHang("1234567890123456")):
        print(f"  * {cach.in_hoa_don(so_tien)}")

    # Lỗi thường gặp 1: tạo đối tượng từ lớp trừu tượng
    try:
        PhuongThucThanhToan()
    except TypeError as e:
        print(f"  * Lỗi 1: {e}")
    # Lỗi thường gặp 2: lớp con quên viết hàm bắt buộc
    try:
        ViThieHam()
    except TypeError as e:
        print(f"  * Lỗi 2: {e}")
    # Lỗi thường gặp 3: giá trị enum không tồn tại
    try:
        TrangThaiDon(99)
    except ValueError as e:
        print(f"  * Lỗi 3: {e}")
    # Lỗi thường gặp 4: gán trùng tên / sửa Enum
    try:
        TrangThaiDon.DA_GIAO = 5
    except AttributeError as e:
        print(f"  * Lỗi 4: {e}")


def main():
    print("=" * 70)
    print("🚀 BÀI 05: ENUM VÀ LỚP TRỪU TƯỢNG (ABC)")
    print("=" * 70)
    phan_1_enum_co_ban()
    phan_2_flag()
    phan_3_thuc_te()
    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 05!")
    print("=" * 70)


if __name__ == "__main__":
    main()

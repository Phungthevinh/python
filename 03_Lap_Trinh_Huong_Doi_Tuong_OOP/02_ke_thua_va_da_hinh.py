"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 02_ke_thua_va_da_hinh.py
Tags: #inheritance #polymorphism #abstract_base_class #abc #mro #super
Cấp độ: Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Nắm vững Kế thừa đơn và Đa kế thừa với hàm `super()`.
2. Hiểu thuật toán giải quyết thứ tự phương thức MRO (Method Resolution Order - C3 Linearization).
3. Sử dụng Lớp cơ sở trừu tượng (Abstract Base Class - ABC) để thiết lập hợp đồng giao diện.
4. Triển khai tính Đa hình (Polymorphism) và phong cách Duck Typing chuẩn Python.
"""

from abc import ABC, abstractmethod


# 0. Kế thừa cơ bản, Overriding, super() mở rộng phương thức & Name Mangling
class TaiKhoanNganHang:
    loai_tien = "VND"  # Class attribute được lớp con thừa hưởng

    def __init__(self, chu_tai_khoan: str, so_du: float, ma_pin: str) -> None:
        self.chu_tai_khoan = chu_tai_khoan
        self._so_du = so_du          # Protected: quy ước dùng trong lớp & lớp con
        self.__ma_pin = ma_pin       # Private: Python đổi tên thành _TaiKhoanNganHang__ma_pin

    def thong_tin(self) -> str:
        return f"Chủ TK: {self.chu_tai_khoan} | Số dư: {self._so_du:,.0f} {self.loai_tien}"


class TaiKhoanTietKiem(TaiKhoanNganHang):
    def __init__(self, chu_tai_khoan: str, so_du: float, ma_pin: str, lai_suat: float) -> None:
        super().__init__(chu_tai_khoan, so_du, ma_pin)
        self.lai_suat = lai_suat

    # Ghi đè (Override) và mở rộng (Extend) bằng super().thong_tin()
    def thong_tin(self) -> str:
        thong_tin_cha = super().thong_tin()
        return f"{thong_tin_cha} | Lãi suất: {self.lai_suat:.1%}/năm"

    def kiem_tra_quyen_truy_cap(self) -> str:
        try:
            _ = self.__ma_pin  # type: ignore[attr-defined]
            return "Truy cập được __ma_pin"
        except AttributeError:
            return (
                f"Không truy cập trực tiếp được __ma_pin (Name Mangling)! "
                f"Nhưng _so_du vẫn đọc được: {self._so_du:,.0f}"
            )


# 1. Định nghĩa Lớp Trừu tượng (Contract / Interface)
class ThanhToan(ABC):
    @abstractmethod
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        """Mọi lớp con kế thừa bắt buộc phải override phương thức này."""
        pass


class ThanhToanTheTinDung(ThanhToan):
    def __init__(self, so_the: str) -> None:
        self.so_the = so_the[-4:]  # Chỉ lưu 4 số cuối vì lý do an toàn

    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Thẻ Visa/Mastercard **{self.so_the}] Đã thanh toán {so_tien:,.0f} VND"


class ThanhToanViDienTu(ThanhToan):
    def __init__(self, so_dien_thoai: str) -> None:
        self.so_dien_thoai = so_dien_thoai

    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Ví Điện Tử ({self.so_dien_thoai})] Đã trừ thành công {so_tien:,.0f} VND"


# Minh họa Duck Typing: Class này KHÔNG kế thừa từ ThanhToan, nhưng vẫn có hàm xu_ly_giao_dich
class ThanhToanTienMat:
    def xu_ly_giao_dich(self, so_tien: float) -> str:
        return f"[Tiền Mặt] Thu ngân đã nhận đủ {so_tien:,.0f} VND tiền mặt tại quầy"


# 2. Đa Kế thừa và Thuật toán MRO
class Loggable:
    def ghi_nhat_ky(self, noi_dung: str) -> str:
        return f"[AUDIT LOG]: {noi_dung}"


class DonHang(ThanhToanTheTinDung, Loggable):
    def __init__(self, ma_don: str, so_the: str) -> None:
        super().__init__(so_the)
        self.ma_don = ma_don


# Minh họa Diamond Problem & Cooperative super() (mỗi lớp chỉ __init__ đúng 1 lần)
class ThietBi:
    def __init__(self, ten: str, **kwargs: object) -> None:
        super().__init__(**kwargs)
        self.ten = ten
        self.lich_su_khoi_tao: list[str] = ["ThietBi"]


class MayIn(ThietBi):
    def __init__(self, toc_do_in: int, **kwargs: object) -> None:
        super().__init__(**kwargs)
        self.toc_do_in = toc_do_in
        self.lich_su_khoi_tao.append("MayIn")


class MayQuet(ThietBi):
    def __init__(self, dpi: int, **kwargs: object) -> None:
        super().__init__(**kwargs)
        self.dpi = dpi
        self.lich_su_khoi_tao.append("MayQuet")


class MayDaNang(MayIn, MayQuet):
    def __init__(self, ten: str, toc_do_in: int, dpi: int) -> None:
        super().__init__(ten=ten, toc_do_in=toc_do_in, dpi=dpi)
        self.lich_su_khoi_tao.append("MayDaNang")


# 3. Hàm thể hiện tính Đa hình (Polymorphism / Duck typing)
def thanh_toan_hoa_don(cong_thanh_toan: ThanhToan, tong_tien: float) -> str:
    """Hàm này không cần biết chính xác là thẻ tín dụng hay ví điện tử, chỉ cần có xu_ly_giao_dich()."""
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_02: KẾ THỪA, ĐA HÌNH VÀ LỚP TRỪU TƯỢNG (ABC)")
    print("=" * 70)

    # 0. Kế thừa cơ bản, Overriding, super() & Name Mangling
    print("\n--- 0. KẾ THỪA CƠ BẢN, OVERRIDING, SUPER() & NAME MANGLING ---")
    tk = TaiKhoanTietKiem("Nguyễn Văn A", 50_000_000, "123456", 0.065)
    print(f"  * Thông tin mở rộng: {tk.thong_tin()}")
    print(f"  * Kiểm tra tầm vực : {tk.kiem_tra_quyen_truy_cap()}")

    # 1. Đa hình trong thực tế
    print("\n--- 1. TÍNH ĐA HÌNH (POLYMORPHISM) & DUCK TYPING ---")
    phuong_thuc_1 = ThanhToanTheTinDung("4111111111118899")
    phuong_thuc_2 = ThanhToanViDienTu("0987654321")
    phuong_thuc_3 = ThanhToanTienMat()  # Duck Typing (Không kế thừa từ ThanhToan)

    print("--- INPUT ---")
    print("Chuyển các hình thức thanh toán khác nhau vào cùng một cổng xử lý chung.")

    print("--- OUTPUT ---")
    print(thanh_toan_hoa_don(phuong_thuc_1, 2_500_000))
    print(thanh_toan_hoa_don(phuong_thuc_2, 350_000))
    # Chạy trơn tru ở runtime nhờ Duck Typing (để kiểm tra tĩnh chuẩn, dùng typing.Protocol ở Bài 04)
    print(thanh_toan_hoa_don(phuong_thuc_3, 100_000))  # type: ignore[arg-type]

    # 2. Đa kế thừa và MRO
    print("\n--- 2. ĐA KẾ THỪA VÀ MRO (METHOD RESOLUTION ORDER) ---")
    don = DonHang("DH-9999", "1234567890123456")
    print("--- INPUT ---: Khởi tạo DonHang kế thừa (ThanhToanTheTinDung, Loggable)")
    print("--- OUTPUT ---:")
    print(f"  * Xử lý giao dịch: {don.xu_ly_giao_dich(1_200_000)}")
    print(f"  * Ghi nhật ký: {don.ghi_nhat_ky('Giao dịch hoàn tất')}")
    print(f"\n  * Thứ tự giải quyết phương thức (MRO) của DonHang:")
    for cls in DonHang.__mro__:
        print(f"     -> {cls.__name__}")

    may = MayDaNang("Canon MF244", toc_do_in=27, dpi=600)
    print(f"\n  * Diamond Problem với Cooperative super() trên MayDaNang:")
    print(f"     -> Thiết bị: {may.ten} | In: {may.toc_do_in} trang/phút | Quét: {may.dpi} DPI")
    print(f"     -> Thứ tự __init__ đã chạy: {' -> '.join(may.lich_su_khoi_tao)}")
    print(f"     -> MRO MayDaNang: {' -> '.join(c.__name__ for c in MayDaNang.__mro__)}")

    # 3. Phân biệt isinstance() vs type() và issubclass()
    print("\n--- 3. KIỂM TRA QUAN HỆ KIỂU: isinstance() VS type() VS issubclass() ---")
    print("--- INPUT ---: Kiểm tra visa (ThanhToanTheTinDung) với ThanhToan (ABC cha)")
    print("--- OUTPUT ---:")
    print(f"  * type(phuong_thuc_1) is ThanhToan         : {type(phuong_thuc_1) is ThanhToan} (Bỏ qua kế thừa!)")
    print(f"  * isinstance(phuong_thuc_1, ThanhToan)     : {isinstance(phuong_thuc_1, ThanhToan)} (Chuẩn mực đa hình!)")
    print(f"  * issubclass(ThanhToanTheTinDung, ThanhToan): {issubclass(ThanhToanTheTinDung, ThanhToan)}")
    print(f"  * issubclass(DonHang, Loggable)            : {issubclass(DonHang, Loggable)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


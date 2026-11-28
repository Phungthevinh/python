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


# 3. Hàm thể hiện tính Đa hình (Polymorphism / Duck typing)
def thanh_toan_hoa_don(cong_thanh_toan: ThanhToan, tong_tien: float) -> str:
    """Hàm này không cần biết chính xác là thẻ tín dụng hay ví điện tử, chỉ cần có xu_ly_giao_dich()."""
    return cong_thanh_toan.xu_ly_giao_dich(tong_tien)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_02: KẾ THỪA, ĐA HÌNH VÀ LỚP TRỪU TƯỢNG (ABC)")
    print("=" * 70)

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
    print(f"\n  * Thứ tự giải quyết phương thức (MRO):")
    for cls in DonHang.__mro__:
        print(f"     -> {cls.__name__}")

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


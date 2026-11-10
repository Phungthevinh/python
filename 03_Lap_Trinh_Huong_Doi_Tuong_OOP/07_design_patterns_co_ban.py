"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 07_design_patterns_co_ban.py
Tags: #design_patterns #singleton #factory #strategy #observer
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu và áp dụng mẫu Singleton (chỉ duy nhất 1 cá thể tồn tại).
2. Áp dụng mẫu Factory (xưởng tạo đối tượng linh hoạt không phụ thuộc class con).
3. Áp dụng mẫu Strategy (thay đổi thuật toán / cách xử lý lúc runtime).
4. Áp dụng mẫu Observer (phát thông báo cho các bên quan sát khi có sự kiện).
"""

from abc import ABC, abstractmethod


# ============================================================================
# 1. MẪU SINGLETON (CHỈ MỘT CÁ THỂ DUY NHẤT)
# ============================================================================
class CauHinhHeThong:
    _instance = None

    def __new__(cls, *args, **kwargs):
        # Can thiệp vào quá trình cấp phát vùng nhớ __new__
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.du_lieu = {}
        return cls._instance


# ============================================================================
# 2. MẪU FACTORY (XƯỞNG TẠO ĐỐI TƯỢNG THÔNG BÁO)
# ============================================================================
class DichVuThongBao(ABC):
    @abstractmethod
    def gui(self, nguoi_nhan: str, noi_dung: str) -> str:
        pass


class ThongBaoEmail(DichVuThongBao):
    def gui(self, nguoi_nhan: str, noi_dung: str) -> str:
        return f"[EMAIL gửi tới {nguoi_nhan}]: {noi_dung}"


class ThongBaoSMS(DichVuThongBao):
    def gui(self, nguoi_nhan: str, noi_dung: str) -> str:
        return f"[SMS gửi tới {nguoi_nhan}]: {noi_dung}"


class ThongBaoZalo(DichVuThongBao):
    def gui(self, nguoi_nhan: str, noi_dung: str) -> str:
        return f"[ZALO gửi tới {nguoi_nhan}]: {noi_dung}"


class XuongThongBao:
    """Factory: Nhận vào loại thông báo và trả về đối tượng tương ứng"""
    @staticmethod
    def tao_dich_vu(loai: str) -> DichVuThongBao:
        loai = loai.strip().lower()
        if loai == "email":
            return ThongBaoEmail()
        elif loai == "sms":
            return ThongBaoSMS()
        elif loai == "zalo":
            return ThongBaoZalo()
        raise ValueError(f"Không hỗ trợ loại thông báo: {loai}")


# ============================================================================
# 3. MẪU STRATEGY (CHIẾN LƯỢC THANH TOÁN)
# ============================================================================
class ChienLuocThanhToan(ABC):
    @abstractmethod
    def thanh_toan(self, so_tien: float) -> str:
        pass


class ThanhToanMoMo(ChienLuocThanhToan):
    def thanh_toan(self, so_tien: float) -> str:
        return f"Đã thanh toán {so_tien:,.0f} VND qua Ví điện tử MoMo (Quét mã QR)."


class ThanhToanTheTinDung(ChienLuocThanhToan):
    def thanh_toan(self, so_tien: float) -> str:
        return f"Đã quẹt thẻ tín dụng Visa/MasterCard số tiền {so_tien:,.0f} VND."


class GioHang:
    def __init__(self, chien_luoc: ChienLuocThanhToan):
        self.chien_luoc = chien_luoc # Có thể hoán đổi bất kỳ lúc nào

    def dat_chien_luoc(self, chien_luoc_moi: ChienLuocThanhToan):
        self.chien_luoc = chien_luoc_moi

    def thanh_toan_don_hang(self, tong_tien: float):
        return self.chien_luoc.thanh_toan(tong_tien)


# ============================================================================
# 4. MẪU OBSERVER (NGƯỜI QUAN SÁT / XUẤT BẢN - ĐĂNG KÝ)
# ============================================================================
class NguoiQuanSat(ABC):
    @abstractmethod
    def cap_nhat(self, ten_video: str):
        pass


class NguoiDangKy(NguoiQuanSat):
    def __init__(self, ten: str):
        self.ten = ten

    def cap_nhat(self, ten_video: str):
        print(f"  🔔 [{self.ten}] nhận được thông báo: Có video mới '{ten_video}'!")


class KenhYouTube:
    def __init__(self, ten_kenh: str):
        self.ten_kenh = ten_kenh
        self._danh_sach_sub: list[NguoiQuanSat] = []

    def dang_ky(self, sub: NguoiQuanSat):
        self._danh_sach_sub.append(sub)

    def huy_dang_ky(self, sub: NguoiQuanSat):
        self._danh_sach_sub.remove(sub)

    def dang_video_moi(self, tieu_de: str):
        print(f"\n🎬 Kênh [{self.ten_kenh}] vừa đăng video: '{tieu_de}'")
        for sub in self._danh_sach_sub:
            sub.cap_nhat(tieu_de)


def main():
    print("=" * 70)
    print("BÀI 07: CÁC MẪU THIẾT KẾ (DESIGN PATTERNS) CƠ BẢN TRONG PYTHON")
    print("=" * 70)

    # 1. Singleton
    print("\n[1. KIỂM CHỨNG SINGLETON]")
    cfg1 = CauHinhHeThong()
    cfg1.du_lieu["app_name"] = "Học Python Pro"
    cfg2 = CauHinhHeThong()
    print("cfg1 is cfg2:", cfg1 is cfg2)
    print("Dữ liệu đọc từ cfg2:", cfg2.du_lieu.get("app_name"))

    # 2. Factory
    print("\n[2. KIỂM CHỨNG FACTORY]")
    for loai, nguoi in [("email", "an@gmail.com"), ("zalo", "0901234567")]:
        dich_vu = XuongThongBao.tao_dich_vu(loai)
        print(dich_vu.gui(nguoi, "Đơn hàng của bạn đã được đóng gói!"))

    # 3. Strategy
    print("\n[3. KIỂM CHỨNG STRATEGY]")
    don_hang = GioHang(chien_luoc=ThanhToanMoMo())
    print(don_hang.thanh_toan_don_hang(250000))
    # Đổi chiến lược sang thẻ tín dụng
    don_hang.dat_chien_luoc(ThanhToanTheTinDung())
    print(don_hang.thanh_toan_don_hang(1200000))

    # 4. Observer
    print("\n[4. KIỂM CHỨNG OBSERVER]")
    kenh = KenhYouTube("Lập Trình Python Cùng AI")
    user_an = NguoiDangKy("Văn An")
    user_binh = NguoiDangKy("Thanh Bình")
    kenh.dang_ky(user_an)
    kenh.dang_ky(user_binh)
    kenh.dang_video_moi("Hướng dẫn làm chủ Python 3.15 trong 30 phút")

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 07 DESIGN PATTERNS!")
    print("=" * 70)


if __name__ == "__main__":
    main()


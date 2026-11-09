"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 01_lop_doi_tuong_va_phuong_thuc.py
Tags: #oop #class #instance #classmethod #staticmethod #property #encapsulation
Cấp độ: Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Nắm vững cấu trúc Class, Instance, thuộc tính lớp (Class Attribute) vs thuộc tính thể hiện.
2. Phân biệt rõ 3 loại phương thức: Instance Method (self), Class Method (@classmethod / cls),
   và Static Method (@staticmethod).
3. Đóng gói dữ liệu (Encapsulation), bảo vệ biến với `@property`, setter và deleter.
"""


class TaiKhoanNganHang:
    # Biến lớp (Class Attribute) dùng chung cho tất cả các tài khoản
    lai_suat_nam: float = 0.05
    tong_so_tai_khoan: int = 0

    def __init__(self, chu_tai_khoan: str, so_du_ban_dau: float = 0.0) -> None:
        self.chu_tai_khoan: str = chu_tai_khoan
        # Thuộc tính private với tiền tố 2 dấu gạch dưới __ (Name Mangling)
        self.__so_du: float = max(0.0, so_du_ban_dau)
        TaiKhoanNganHang.tong_so_tai_khoan += 1

    # --- ENCAPSULATION VỚI PROPERTY ---
    @property
    def so_du(self) -> float:
        """Getter: Đọc số dư một cách an toàn."""
        return self.__so_du

    @so_du.setter
    def so_du(self, gia_tri_moi: float) -> None:
        """Setter: Kiểm duyệt giá trị trước khi gán."""
        if gia_tri_moi < 0:
            raise ValueError("Số dư tài khoản không thể mang giá trị âm!")
        self.__so_du = gia_tri_moi

    # --- INSTANCE METHOD (PHƯƠNG THỨC THỂ HIỆN) ---
    def gui_tien(self, so_tien: float) -> str:
        if so_tien <= 0:
            return "Số tiền gửi phải lớn hơn 0!"
        self.__so_du += so_tien
        return f"Nạp thành công {so_tien:,.0f} VND. Số dư mới: {self.__so_du:,.0f} VND"

    # --- CLASS METHOD (PHƯƠNG THỨC LỚP) ---
    @classmethod
    def cap_nhat_lai_suat(cls, lai_suat_moi: float) -> str:
        cls.lai_suat_nam = lai_suat_moi
        return f"Cập nhật lãi suất toàn hệ thống thành: {cls.lai_suat_nam * 100}%/năm"

    # --- STATIC METHOD (PHƯƠNG THỨC TĨNH) ---
    @staticmethod
    def la_so_tai_khoan_hop_le(stk: str) -> bool:
        """Hàm tiện ích độc lập, không phụ thuộc vào self hay cls."""
        return stk.isdigit() and len(stk) >= 8


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_01: LỚP, ĐỐI TƯỢNG VÀ PHƯƠNG THỨC TRONG PYTHON")
    print("=" * 70)

    # 1. Khởi tạo đối tượng
    print("\n--- 1. KHỞI TẠO ĐỐI TƯỢNG VÀ TRUY XUẤT THUỘC TÍNH ---")
    tk = TaiKhoanNganHang("Nguyễn Văn Minh", 1_000_000)
    print("--- INPUT ---: Khởi tạo TaiKhoanNganHang('Nguyễn Văn Minh', 1_000_000)")
    print("--- OUTPUT ---:")
    print(f"  * Chủ tài khoản: {tk.chu_tai_khoan}")
    print(f"  * Số dư đọc qua @property: {tk.so_du:,.0f} VND")

    # 2. Thao tác phương thức thể hiện
    print("\n--- 2. PHƯƠNG THỨC THỂ HIỆN (INSTANCE METHOD) ---")
    print(f"--- OUTPUT ---: {tk.gui_tien(500_000)}")

    # 3. Thao tác Class Method và Static Method
    print("\n--- 3. CLASS METHOD VÀ STATIC METHOD ---")
    print("--- INPUT ---: TaiKhoanNganHang.cap_nhat_lai_suat(0.065)")
    thong_bao = TaiKhoanNganHang.cap_nhat_lai_suat(0.065)
    print(f"--- OUTPUT ---: {thong_bao}")

    stk_test1 = "0123456789"
    stk_test2 = "ABC1234"
    print(f"\nKiểm tra STK '{stk_test1}' hợp lệ: {TaiKhoanNganHang.la_so_tai_khoan_hop_le(stk_test1)}")
    print(f"Kiểm tra STK '{stk_test2}' hợp lệ: {TaiKhoanNganHang.la_so_tai_khoan_hop_le(stk_test2)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


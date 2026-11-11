"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 01_lop_doi_tuong_va_phuong_thuc.py
Tags: #oop #class #instance #init #constructor #self #classmethod #staticmethod #property
Cấp độ: Từ cơ bản đến Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất hàm khởi tạo `__init__` (Constructor) và biến trỏ `self`.
2. Phân biệt thuộc tính thể hiện (Instance Attribute) vs thuộc tính lớp (Class Attribute).
3. Làm chủ 3 loại phương thức: Instance Method, Class Method (@classmethod), và Static Method (@staticmethod).
4. Đóng gói dữ liệu an toàn với thuộc tính Private `__` và bộ kiểm soát `@property`.
==============================================================================
"""


class TaiKhoanNganHang:
    # 1. BIẾN CỦA LỚP (Class Attribute) - Dùng chung cho toàn hệ thống
    lai_suat_nam: float = 0.05
    tong_so_tai_khoan: int = 0

    # 2. HÀM KHỞI TẠO __init__ (Constructor): Tự động chạy khi đối tượng được sinh ra!
    def __init__(self, chu_tai_khoan: str, so_du_ban_dau: float = 0.0) -> None:
        """
        __init__ viết tắt của Initialization.
        - Tham số self: Đại diện cho chính đối tượng vừa được tạo trong RAM.
        - Tham số chu_tai_khoan, so_du_ban_dau: Thông số đầu vào do người dùng truyền tới.
        """
        print(f"  ⚡ [__init__ đang chạy]: Đang làm thủ tục cấp tài khoản cho '{chu_tai_khoan}'...")
        
        # BIẾN CỦA ĐỐI TƯỢNG (Instance Attributes)
        self.chu_tai_khoan: str = chu_tai_khoan
        
        # Biến private với 2 dấu gạch dưới __ (Name Mangling)
        self.__so_du: float = max(0.0, so_du_ban_dau)
        
        # Cập nhật biến của Lớp
        TaiKhoanNganHang.tong_so_tai_khoan += 1

    # --- 3. ĐÓNG GÓI DỮ LIỆU VỚI PROPERTY (GETTER & SETTER) ---
    @property
    def so_du(self) -> float:
        """Getter: Cho phép đọc số dư an toàn."""
        return self.__so_du

    @so_du.setter
    def so_du(self, gia_tri_moi: float) -> None:
        """Setter: Kiểm duyệt giá trị trước khi gán."""
        if gia_tri_moi < 0:
            raise ValueError("Cảnh báo: Số dư tài khoản không thể mang giá trị âm!")
        self.__so_du = gia_tri_moi

    # --- 4. INSTANCE METHOD (PHƯƠNG THỨC THỂ HIỆN - CÓ SELF) ---
    def gui_tien(self, so_tien: float) -> str:
        """Thao tác trên đối tượng cá nhân cụ thể."""
        if so_tien <= 0:
            raise ValueError("Số tiền gửi phải lớn hơn 0!")
        self.__so_du += so_tien
        return f"Nạp thành công {so_tien:,.0f} VND. Số dư mới: {self.__so_du:,.0f} VND"

    # --- 5. CLASS METHOD (PHƯƠNG THỨC LỚP - CÓ CLS) ---
    @classmethod
    def cap_nhat_lai_suat(cls, lai_suat_moi: float) -> str:
        """Thao tác trên dữ liệu dùng chung của cả lớp."""
        cls.lai_suat_nam = lai_suat_moi
        return f"Cập nhật lãi suất toàn ngân hàng thành: {cls.lai_suat_nam * 100:.1f}%/năm"

    # --- 6. STATIC METHOD (PHƯƠNG THỨC TĨNH - KHÔNG CÓ SELF HAY CLS) ---
    @staticmethod
    def la_so_tai_khoan_hop_le(stk: str) -> bool:
        """Hàm tiện ích độc lập, kiểm tra định dạng chuỗi số tài khoản."""
        return stk.isdigit() and len(stk) >= 8


def main() -> None:
    print("=" * 75)
    print("📘 BÀI HỌC: LỚP, HÀM KHỞI TẠO __init__, BIẾN SELF VÀ CÁC LOẠI PHƯƠNG THỨC")
    print("=" * 75)

    # 1. Minh họa __init__ tự động kích hoạt khi tạo đối tượng
    print("\n--- 1. CƠ CHẾ HOẠT ĐỘNG CỦA HÀM KHỞI TẠO __init__ ---")
    print("--- INPUT ---: Khởi tạo 2 đối tượng mới")
    print("  Dòng 1: tk1 = TaiKhoanNganHang('Nguyễn Văn An', 2_000_000)")
    tk1 = TaiKhoanNganHang("Nguyễn Văn An", 2_000_000)

    print("  Dòng 2: tk2 = TaiKhoanNganHang('Trần Thị Bình') [Không truyền số dư ban đầu]")
    tk2 = TaiKhoanNganHang("Trần Thị Bình")  # Nhận giá trị mặc định so_du_ban_dau = 0.0

    print("\n--- OUTPUT ---:")
    print(f"  * Tài khoản 1: Chủ sở hữu = {tk1.chu_tai_khoan} | Số dư = {tk1.so_du:,.0f} VND")
    print(f"  * Tài khoản 2: Chủ sở hữu = {tk2.chu_tai_khoan} | Số dư = {tk2.so_du:,.0f} VND")
    print(f"  * Biến lớp đếm tổng: Đã tạo {TaiKhoanNganHang.tong_so_tai_khoan} tài khoản!")

    # 2. Thao tác Instance Method
    print("\n--- 2. THAO TÁC INSTANCE METHOD (PHƯƠNG THỨC THỂ HIỆN) ---")
    print("--- INPUT ---: tk1.gui_tien(500_000)")
    ket_qua_nap = tk1.gui_tien(500_000)
    print(f"--- OUTPUT ---: {ket_qua_nap}")

    # 3. Thao tác Class Method và Static Method
    print("\n--- 3. THAO TÁC CLASS METHOD VÀ STATIC METHOD ---")
    print("--- INPUT ---: TaiKhoanNganHang.cap_nhat_lai_suat(0.065)")
    thong_bao_ls = TaiKhoanNganHang.cap_nhat_lai_suat(0.065)
    print(f"--- OUTPUT ---: {thong_bao_ls}")

    stk_test1 = "0123456789"
    stk_test2 = "ABC1234"
    print(f"Kiểm tra định dạng STK '{stk_test1}' hợp lệ: {TaiKhoanNganHang.la_so_tai_khoan_hop_le(stk_test1)}")
    print(f"Kiểm tra định dạng STK '{stk_test2}' hợp lệ: {TaiKhoanNganHang.la_so_tai_khoan_hop_le(stk_test2)}")

    # 4. Thao tác Tính đóng gói (Encapsulation, Property và Name Mangling)
    print("\n--- 4. TÍNH ĐÓNG GÓI, PROPERTY VÀ NAME MANGLING ---")
    print("--- INPUT ---: Gán số dư hợp lệ qua setter: tk1.so_du = 3_000_000")
    tk1.so_du = 3_000_000
    print(f"--- OUTPUT ---: Số dư mới qua property: {tk1.so_du:,.0f} VND")

    print("\n--- INPUT ---: Cố tình gán số dư âm: tk1.so_du = -500_000")
    try:
        tk1.so_du = -500_000
    except ValueError as e:
        print(f"--- OUTPUT ---: [Chặn thành công]: {e}")

    print("\n--- INPUT ---: Truy cập trực tiếp biến private tk1.__so_du")
    try:
        _ = tk1.__so_du  # type: ignore[attr-defined]
    except AttributeError as e:
        print(f"--- OUTPUT ---: [Bị chặn bởi Name Mangling]: {e}")
        print(f"  Thực chất Python đã đổi tên thành: '_TaiKhoanNganHang__so_du' (Giá trị: {getattr(tk1, '_TaiKhoanNganHang__so_du'):,.0f} VND)")

    print("\n" + "=" * 75)
    print("✅ BÀI HỌC HOÀN THÀNH: Bạn đã nắm vững 100% bản chất của __init__, self và Encapsulation!")
    print("=" * 75)


if __name__ == "__main__":
    main()

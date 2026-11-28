"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 06_property_descriptor_va_metaclass.py
Tags: #property #setter #classmethod #staticmethod #descriptor #metaclass
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Dùng @property, setter để đóng gói dữ liệu và kiểm tra tính hợp lệ.
2. Phân biệt @classmethod, @staticmethod và phương thức thường.
3. Hiểu cơ chế Descriptor protocol (__get__, __set__, __set_name__).
4. Ứng dụng __init_subclass__ và hiểu bản chất Metaclass trong Python.
"""


# ============================================================================
# PHẦN 1: @property VÀ @setter (KIỂM SOÁT TRUY CẬP THUỘC TÍNH)
# ============================================================================
class TaiKhoanNganHang:
    def __init__(self, chu_tk: str, so_du_ban_dau: float):
        self.chu_tk = chu_tk
        self._so_du = float(so_du_ban_dau) # Thuộc tính riêng tư quy ước (_so_du)

    @property
    def so_du(self) -> float:
        """Getter: Cho phép đọc thuộc tính như biến thường: tk.so_du"""
        return self._so_du

    @so_du.setter
    def so_du(self, gia_tri_moi: float):
        """Setter: Kiểm tra tính hợp lệ trước khi cho phép gán giá trị mới"""
        if gia_tri_moi < 0:
            raise ValueError(f"Số dư không thể là số âm! Bạn đã truyền: {gia_tri_moi}")
        self._so_du = float(gia_tri_moi)

    @so_du.deleter
    def so_du(self):
        """Deleter: Chặn hành vi xóa thuộc tính nhạy cảm hoặc dọn dẹp tài nguyên"""
        raise AttributeError("Bảo mật: Không được phép xóa thuộc tính số dư tài khoản!")

    @property
    def thong_tin(self) -> str:
        """Thuộc tính tính toán (Computed property)"""
        return f"Chủ tài khoản: {self.chu_tk} | Số dư: {self._so_du:,.0f} VND"


# ============================================================================
# PHẦN 2: @classmethod VÀ @staticmethod
# ============================================================================
class NguoiDung:
    tong_so_nguoi_dung = 0 # Biến cấp độ Class

    def __init__(self, ten: str, tuoi: int):
        self.ten = ten
        self.tuoi = tuoi
        NguoiDung.tong_so_nguoi_dung += 1

    # 1. Phương thức cá thể (Instance method) - nhận self
    def chao(self) -> str:
        return f"Xin chào, tôi là {self.ten}, {self.tuoi} tuổi."

    # 2. Phương thức lớp (Class method) - nhận cls, thường dùng làm hàm khởi tạo phụ (Factory)
    @classmethod
    def tu_chuoi_csv(cls, chuoi: str):
        """Tạo đối tượng NguoiDung từ chuỗi 'Tên,Tuổi'"""
        ten, tuoi = chuoi.split(",")
        return cls(ten.strip(), int(tuoi.strip()))

    # 3. Phương thức tĩnh (Static method) - không nhận self cũng không nhận cls
    @staticmethod
    def la_tuoi_lao_dong(tuoi: int) -> bool:
        """Hàm tiện ích độc lập, logic thuộc phạm trù người dùng"""
        return 18 <= tuoi <= 62


# ============================================================================
# PHẦN 3: DESCRIPTOR PROTOCOL (__get__, __set__, __set_name__)
# ============================================================================
class SoDuong:
    """Descriptor tái sử dụng: Đảm bảo thuộc tính luôn là số dương > 0"""
    def __set_name__(self, owner, name):
        # Tự động lấy tên thuộc tính mà descriptor được gán vào
        self.ten_thuoc_tinh = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.ten_thuoc_tinh, 0)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(f"Thuộc tính '{self.ten_thuoc_tinh[1:]}' phải lớn hơn 0!")
        setattr(instance, self.ten_thuoc_tinh, value)


class SanPham:
    # Cả gia và so_luong đều dùng chung 1 logic kiểm tra số dương!
    gia = SoDuong()
    so_luong = SoDuong()

    def __init__(self, ten: str, gia: float, so_luong: int):
        self.ten = ten
        self.gia = gia
        self.so_luong = so_luong


# ============================================================================
# PHẦN 4: __init_subclass__ VÀ NHẬP MÔN METACLASS
# ============================================================================
class PluginBase:
    """Minh họa __init_subclass__: Tự động đăng ký các plugin con kế thừa"""
    danh_sach_plugin = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.danh_sach_plugin.append(cls)
        print(f"  [Đăng ký Plugin mới]: Đã nạp plugin '{cls.__name__}'")


def main():
    print("=" * 70)
    print("BÀI 06: PROPERTY, DESCRIPTOR VÀ METACLASS TRONG PYTHON")
    print("=" * 70)

    # 1. Thử nghiệm @property
    print("\n[PHẦN 1: @property & Setter]")
    tk = TaiKhoanNganHang("Nguyễn Văn An", 5000000)
    print(tk.thong_tin)
    tk.so_du = 8000000 # Gán như biến thường nhưng chạy qua setter!
    print("Số dư mới cập nhật:", tk.so_du)
    try:
        tk.so_du = -200000
    except ValueError as e:
        print("Bắt lỗi khi gán số dư âm:", e)
    try:
        del tk.so_du
    except AttributeError as e:
        print("Bắt lỗi khi cố tình xóa số dư (Deleter):", e)

    # 2. Thử nghiệm @classmethod & @staticmethod
    print("\n[PHẦN 2: @classmethod & @staticmethod]")
    u1 = NguoiDung("Bình", 25)
    u2 = NguoiDung.tu_chuoi_csv("Cường, 30")
    print("Người dùng 1:", u1.chao())
    print("Người dùng 2:", u2.chao())
    print("Tổng số người dùng đã tạo:", NguoiDung.tong_so_nguoi_dung)
    print("Tuổi 15 có đủ tuổi lao động?", NguoiDung.la_tuoi_lao_dong(15))
    print("Tuổi 25 có đủ tuổi lao động?", NguoiDung.la_tuoi_lao_dong(25))

    # 3. Thử nghiệm Descriptor
    print("\n[PHẦN 3: Descriptor Protocol]")
    sp = SanPham("Bàn phím cơ", 1500000, 10)
    print(f"Sản phẩm: {sp.ten} - Giá: {sp.gia:,} - SL: {sp.so_luong}")
    try:
        sp.gia = -500
    except ValueError as e:
        print("Descriptor bắt lỗi gán sai:", e)

    # 4. Thử nghiệm Plugin __init_subclass__
    print("\n[PHẦN 4: __init_subclass__ & Metaprogramming]")

    class PluginBaoCaoPDF(PluginBase):
        pass

    class PluginXuatExcel(PluginBase):
        pass

    print(f"Tổng số plugin đã tự động đăng ký: {len(PluginBase.danh_sach_plugin)}")
    for p in PluginBase.danh_sach_plugin:
        print(" -", p.__name__)

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 06 OOP NÂNG CAO!")
    print("=" * 70)


if __name__ == "__main__":
    main()


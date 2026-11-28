"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 01_xu_ly_ngoai_le_exception_groups.py
Tags: #exceptions #try_except #raise #custom_exception #exception_chaining #pep654 #add_note
Cấp độ: Từ cơ bản đến Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu bản chất chu trình cứu hộ lỗi: `try - except - else - finally`.
2. Thành thạo lệnh `raise` để chủ động ném lỗi và kiểm tra dữ liệu nghiệp vụ.
3. Tự định nghĩa ngoại lệ tùy biến (Custom Exception) chuyên nghiệp.
4. Nắm vững kỹ thuật Re-raising (`raise` đơn lẻ) và Nối chuỗi lỗi (`raise ... from ...`).
5. Gắn ngữ cảnh chẩn đoán với `add_note()` (PEP 678) và xử lý chùm lỗi `ExceptionGroup` (PEP 654).
==============================================================================
"""

# ==============================================================================
# 1. ĐỊNH NGHĨA CÁC CUSTOM EXCEPTION (NGOẠI LỆ TÙY BIẾN CHO DỰ ÁN)
# ==============================================================================

class NganHangError(Exception):
    """Ngoại lệ gốc cho toàn bộ các nghiệp vụ liên quan đến tài khoản ngân hàng."""
    pass


class SoDuKhongDuError(NganHangError):
    """Ném ra khi số tiền rút lớn hơn số dư hiện có trong tài khoản."""
    def __init__(self, so_du: float, so_rut: float):
        self.so_du = so_du
        self.so_rut = so_rut
        super().__init__(
            f"Giao dịch bị từ chối: Cần rút {so_rut:,.0f}đ nhưng số dư chỉ còn {so_du:,.0f}đ!"
        )


class XacThucKhachHangError(NganHangError):
    """Ném ra khi thông tin tài khoản hoặc mã PIN không hợp lệ."""
    pass


# ==============================================================================
# 2. NGHIỆP VỤ MINH HỌA CÁC CÁCH DÙNG LỆNH `raise`
# ==============================================================================

class TaiKhoanTietKiem:
    """Mô phỏng tài khoản ngân hàng áp dụng chặt chẽ lệnh raise."""
    
    def __init__(self, chu_tai_khoan: str, so_du_ban_dau: float):
        # Mức 1: Dùng raise với các Built-in Exceptions để validate dữ liệu đầu vào
        if not chu_tai_khoan or not chu_tai_khoan.strip():
            raise ValueError("Tên chủ tài khoản không được để trống hoặc chỉ có khoảng trắng!")
        
        if so_du_ban_dau < 0:
            raise ValueError(f"Số dư ban đầu ({so_du_ban_dau}) không thể là số âm!")
        
        self.chu_tai_khoan = chu_tai_khoan.strip()
        self.so_du = float(so_du_ban_dau)

    def gui_tien(self, so_tien: float) -> float:
        """Nạp tiền vào tài khoản."""
        if not isinstance(so_tien, (int, float)):
            raise TypeError(f"Số tiền nạp phải là số thực hoặc số nguyên, không phải {type(so_tien).__name__}!")
        
        if so_tien <= 0:
            raise ValueError(f"Số tiền nạp ({so_tien}) phải lớn hơn 0!")
        
        self.so_du += so_tien
        return self.so_du

    def rut_tien(self, so_tien: float) -> float:
        """
        Rút tiền khỏi tài khoản.
        Mức 2: Dùng raise với Custom Exception tự tạo.
        """
        if so_tien <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0!")
        
        if so_tien > self.so_du:
            # Chủ động thổi còi vi phạm nghiệp vụ tài chính
            raise SoDuKhongDuError(self.so_du, so_tien)
        
        self.so_du -= so_tien
        return self.so_du


# ==============================================================================
# 3. KỸ THUẬT NÂNG CAO VỚI `raise`: RE-RAISE & EXCEPTION CHAINING
# ==============================================================================

def ghi_nhat_ky_va_re_raise(tk: TaiKhoanTietKiem, so_tien_rut: float) -> None:
    """
    Mức 3: Re-raising bằng lệnh `raise` đơn độc.
    Bắt lỗi ở tầng trung gian để ghi log, sau đó ném tiếp lên tầng giao diện người dùng.
    """
    try:
        tk.rut_tien(so_tien_rut)
    except SoDuKhongDuError as e:
        # Ghi log nội bộ cảnh báo gian lận hoặc thiếu tiền
        print(f"      [NHẬT KÝ HỆ THỐNG]: Cảnh báo số dư tài khoản '{tk.chu_tai_khoan}' không đủ.")
        # Lệnh `raise` đứng một mình sẽ ném tiếp chính xác ngoại lệ vừa bắt được lên trên
        raise


def dich_vu_chuyen_khoan_chaining(so_the_dich: str, so_tien: float) -> str:
    """
    Mức 4: Exception Chaining với `raise ... from ...` (PEP 3134).
    Bọc một lỗi cấp thấp (lỗi mạng/phần cứng) thành một lỗi cấp cao có ý nghĩa nghiệp vụ.
    """
    try:
        # Giả lập kết nối mạng ngân hàng bị timeout (lỗi cấp thấp)
        if so_the_dich.startswith("9999"):
            raise ConnectionResetError("Không thể bắt tay với máy chủ đối tác liên ngân hàng")
        return f"Đã chuyển thành công {so_tien:,.0f}đ tới thẻ {so_the_dich}"
    except ConnectionResetError as net_err:
        # Bọc lỗi: Biến ConnectionResetError thành XacThucKhachHangError
        # nhưng giữ lại toàn bộ nguồn gốc nguyên nhân lỗi ban đầu
        loi_nghiep_vu = XacThucKhachHangError(f"Cổng thanh toán tạm thời gián đoạn khi gửi tới thẻ {so_the_dich}")
        loi_nghiep_vu.add_note("Gợi ý: Vui lòng thử lại sau 60 giây hoặc kiểm tra đường truyền!")
        raise loi_nghiep_vu from net_err


# ==============================================================================
# 4. CHẠY THỬ VÀ KIỂM CHỨNG TẤT CẢ CÁC TRƯỜNG HỢP (INPUT / OUTPUT)
# ==============================================================================

def main() -> None:
    print("=" * 75)
    print("📘 BÀI HỌC: XỬ LÝ NGOẠI LỆ, LỆNH RAISE VÀ EXCEPTION GROUPS TRONG PYTHON")
    print("=" * 75)

    # --------------------------------------------------------------------------
    # DEMO 1: Chủ động ném lỗi Built-in với raise ValueError / TypeError
    # --------------------------------------------------------------------------
    print("\n--- 1. CHỦ ĐỘNG NÉM LỖI BUILT-IN VỚI RAISE (VALIDATION) ---")
    print("--- INPUT ---: Khởi tạo tài khoản với số dư âm: -500,000 VND")
    print("--- OUTPUT ---:")
    try:
        tk_loi = TaiKhoanTietKiem("Nguyễn Văn An", -500_000)
    except ValueError as e:
        print(f"  [Đã tóm được lỗi hợp lệ]: {e}")

    # Khởi tạo một tài khoản hợp lệ
    tk_an = TaiKhoanTietKiem("Nguyễn Văn An", 2_000_000)
    print(f"  Khởi tạo thành công tài khoản: {tk_an.chu_tai_khoan} | Số dư: {tk_an.so_du:,.0f} VND")

    # --------------------------------------------------------------------------
    # DEMO 2: Tự tạo và ném Custom Exception (SoDuKhongDuError)
    # --------------------------------------------------------------------------
    print("\n--- 2. TỰ ĐỊNH NGHĨA VÀ NÉM CUSTOM EXCEPTION VỚI RAISE ---")
    print("--- INPUT ---: Tài khoản có 2,000,000đ nhưng yêu cầu rút 3,500,000đ")
    print("--- OUTPUT ---:")
    try:
        tk_an.rut_tien(3_500_000)
    except SoDuKhongDuError as e:
        print(f"  [Bắt được lỗi nghiệp vụ riêng]: {e}")
        print(f"  Thông số chi tiết: Số dư hiện có = {e.so_du:,.0f}đ, Số muốn rút = {e.so_rut:,.0f}đ")

    # --------------------------------------------------------------------------
    # DEMO 3: Bắt lỗi, ghi log và ném tiếp lên trên (Re-raising)
    # --------------------------------------------------------------------------
    print("\n--- 3. RE-RAISING: GHI NHẬT KÝ VÀ NÉM TIẾP LỖI BẰNG RAISE ĐƠN ĐỘC ---")
    print("--- INPUT ---: Gọi hàm trung gian để rút 5,000,000đ")
    print("--- OUTPUT ---:")
    try:
        ghi_nhat_ky_va_re_raise(tk_an, 5_000_000)
    except SoDuKhongDuError as e:
        print(f"  [Tầng Giao Diện Người Dùng nhận lại lỗi sau khi log]: {e}")

    # --------------------------------------------------------------------------
    # DEMO 4: Exception Chaining (raise ... from ...) và add_note() (PEP 678)
    # --------------------------------------------------------------------------
    print("\n--- 4. EXCEPTION CHAINING (RAISE ... FROM ...) & ADD_NOTE() ---")
    print("--- INPUT ---: Chuyển tiền tới số thẻ lỗi mạng '9999-1234'")
    print("--- OUTPUT ---:")
    try:
        dich_vu_chuyen_khoan_chaining("9999-1234", 500_000)
    except XacThucKhachHangError as e:
        print(f"  Lỗi nghiệp vụ hiển thị cho khách: {e}")
        print(f"  Nguyên nhân gốc rễ (Root Cause): {type(e.__cause__).__name__} -> {e.__cause__}")
        if hasattr(e, "__notes__"):
            print(f"  Ghi chú bổ sung (add_note): {e.__notes__}")

    # --------------------------------------------------------------------------
    # DEMO 5: Thứ tự bắt lỗi trong Cây phả hệ Ngoại lệ (Exception Hierarchy)
    # --------------------------------------------------------------------------
    print("\n--- 5. CÂY PHẢ HỆ NGOẠI LỆ & THỨ TỰ BẮT LỖI (SPECIFIC -> GENERIC) ---")
    print("--- INPUT ---: Truy cập khóa không tồn tại trong từ điển cấu hình")
    cau_hinh = {"ip": "127.0.0.1", "port": 8080}
    try:
        _ = cau_hinh["mat_khau"]
    except KeyError as ke:
        print(f"--- OUTPUT ---: [Bắt chính xác KeyError]: Không tìm thấy khóa '{ke}'!")
        print(f"  Quan hệ gia phả: issubclass(KeyError, LookupError) = {issubclass(KeyError, LookupError)}")
        print(f"  Quan hệ gia phả: issubclass(LookupError, Exception) = {issubclass(LookupError, Exception)}")
    except LookupError:
        print("  [Khối này sẽ bị bỏ qua vì KeyError đã bắt ở trên]")
    except Exception as e:
        print(f"  [Bắt lỗi chung]: {e}")

    # --------------------------------------------------------------------------
    # DEMO 6: ExceptionGroup và except* (PEP 654)
    # --------------------------------------------------------------------------
    print("\n--- 6. NÉM CHÙM NHIỀU LỖI ĐỒNG THỜI VỚI EXCEPTIONGROUP (PEP 654) ---")
    print("--- INPUT ---: Phát sinh ExceptionGroup chứa 2 lỗi ValueError và 1 lỗi TypeError")
    print("--- OUTPUT ---:")
    nhom_loi = ExceptionGroup(
        "Lỗi tổng hợp trong tiến trình đồng bộ",
        [
            ValueError("Mã bưu chính không tồn tại"),
            TypeError("Số điện thoại phải là định dạng chuỗi số"),
            ValueError("Ngày sinh không thể nằm ở tương lai"),
        ]
    )
    try:
        raise nhom_loi
    except* ValueError as eg:
        print(f"  * [Đã tóm được {len(eg.exceptions)} lỗi kiểu ValueError]:")
        for err in eg.exceptions:
            print(f"     -> {err}")
    except* TypeError as eg:
        print(f"  * [Đã tóm được {len(eg.exceptions)} lỗi kiểu TypeError]:")
        for err in eg.exceptions:
            print(f"     -> {err}")

    # --------------------------------------------------------------------------
    # DEMO 7: Cú pháp except / except* không ngoặc đơn (PEP 758 - Python 3.14+)
    # --------------------------------------------------------------------------
    print("\n--- 7. CÚ PHÁP EXCEPT KHÔNG NGOẶC ĐƠN (PEP 758 - PYTHON 3.14+/3.15) ---")
    try:
        int("khong_phai_so")
    except ValueError, TypeError:
        print("  * Bắt gọn ValueError, TypeError không cần dấu ngoặc đơn (PEP 758)!")

    print("\n" + "=" * 75)
    print("✅ BÀI HỌC HOÀN THÀNH: Bạn đã nắm vững 100% cách dùng lệnh raise trong Python!")
    print("=" * 75)


if __name__ == "__main__":
    main()

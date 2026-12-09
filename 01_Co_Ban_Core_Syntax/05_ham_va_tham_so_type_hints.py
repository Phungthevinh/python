"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 05_ham_va_tham_so_type_hints.py
Tags: #functions #args_kwargs #positional_only #keyword_only #type_hints #pep695
Cấp độ: Cơ bản đến Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Định nghĩa hàm, giá trị trả về và cạm bẫy tham số mặc định khả biến (Mutable Defaults).
2. Kiểm soát truyền tham số chặt chẽ: Tham số chỉ theo vị trí `/` (Positional-only)
   và tham số bắt buộc dùng tên `*` (Keyword-only).
3. Đóng gói tham số linh hoạt với `*args` và `**kwargs`.
4. Cú pháp gõ tĩnh hiện đại chuẩn Python 3.12 - 3.15 (Cú pháp Generic `[T]` theo PEP 695).
"""

from collections.abc import Callable
from typing import Any, Final, Literal, Self, TypedDict

# ============================================================================
# PHẦN 1: TYPE HINTS CĂN BẢN VÀ NÂNG CAO (PEP 484, PEP 604, PEP 695)
# ============================================================================
def tinh_chi_so_bmi(can_nang_kg: float, chieu_cao_m: float) -> float:
    """
    Quy định kiểu dữ liệu đầu vào và đầu ra cho hàm:
    - can_nang_kg: float (số thực)
    - chieu_cao_m: float (số thực)
    - -> float: Hàm trả về một số thực
    """
    return can_nang_kg / (chieu_cao_m ** 2)


def tao_ho_so(ma_id: int | str, ghi_chu: str | None = None) -> dict[str, str]:
    """
    Minh họa Union Type (|) và Optional/Nullable (str | None):
    - ma_id: có thể là int (102) hoặc str ("NV-102")
    - ghi_chu: chuỗi văn bản hoặc None (mặc định là None)
    """
    return {
        "id": str(ma_id),
        "note": ghi_chu or "Không có ghi chú"
    }


def cong_hai_so_nghiem_ngat(a: int, b: int) -> int:
    """
    Type Hints không tự động chặn lỗi lúc chạy (Runtime).
    Để bắt buộc chặn lỗi lúc chạy, dùng thêm isinstance().
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError(f"Cả a và b bắt buộc là số nguyên (int)! Đã nhận: {type(a).__name__}, {type(b).__name__}")
    return a + b


# PEP 695: Cú pháp Type Alias hiện đại bằng từ khóa 'type'
type DinhDanh = int | str
type DanhSachDiem = list[float]


# Type Hints nâng cao: Final, TypedDict, Literal, Callable, Any, Self
PHIEN_BAN_API: Final[str] = "v2.0"


class HoSoSanPham(TypedDict):
    ma_sp: str
    gia_ban: float
    con_hang: bool


def xu_ly_gia(
    san_pham: HoSoSanPham,
    che_do: Literal["GIAM_GIA", "NGUYEN_GIA"],
    cong_thuc: Callable[[float], float]
) -> float:
    """Minh họa TypedDict, Literal và Callable."""
    if che_do == "GIAM_GIA":
        return cong_thuc(san_pham["gia_ban"])
    return san_pham["gia_ban"]


def ghi_log_tho(du_lieu: Any) -> None:
    """Any chấp nhận mọi kiểu dữ liệu khi chưa thể xác định trước."""
    print(f"   [RAW LOG] {du_lieu!r}")


class CauHinhBuilder:
    """Minh họa kiểu trả về Self (Python 3.11+) cho Method Chaining."""
    def __init__(self) -> None:
        self.tham_so: dict[str, str] = {}

    def dat(self, khoa: str, gia_tri: str) -> Self:
        self.tham_so[khoa] = gia_tri
        return self


def tinh_trung_binh[T: (int, float)](danh_sach: list[T]) -> float:
    """
    Hàm Generic hiện đại với cú pháp [T: (int, float)] (PEP 695).
    Chỉ chấp nhận kiểu int hoặc float.
    """
    if not danh_sach:
        return 0.0
    return sum(danh_sach) / len(danh_sach)


def cau_hinh_ket_noi(
    ip: str,
    port: int,
    /,                       # Phía trước dấu /: Bắt buộc truyền theo vị trí (Positional-only)
    che_do: str = "TCP",
    *,                       # Phía sau dấu *: Bắt buộc truyền theo tên (Keyword-only)
    timeout: int = 30,
    ma_hoa: bool = True
) -> dict[str, str | int | bool]:
    """
    Hàm kiểm soát tham số theo chuẩn PEP 570.
    """
    return {
        "endpoint": f"{ip}:{port}",
        "che_do": che_do,
        "timeout_s": timeout,
        "ma_hoa": ma_hoa
    }


def ghi_nhat_ky(su_kien: str, *thong_tin_bo_sung: str, **metadata: str | int) -> str:
    """
    Minh họa sử dụng *args (tuple) và **kwargs (dict).
    """
    dong_log = f"[LOG] {su_kien}"
    if thong_tin_bo_sung:
        dong_log += f" | Bổ sung: {', '.join(thong_tin_bo_sung)}"
    if metadata:
        meta_str = ", ".join(f"{k}={v}" for k, v in metadata.items())
        dong_log += f" | Metadata: [{meta_str}]"
    return dong_log


def them_vao_danh_sach(item: int, danh_sach: list[int] | None = None) -> list[int]:
    """
    PHÒNG TRÁNH LỖI KINH ĐIỂN: Không dùng `danh_sach: list = []` làm giá trị mặc định.
    Bởi vì danh sách mặc định chỉ được khởi tạo 1 lần duy nhất lúc nạp hàm.
    """
    if danh_sach is None:
        danh_sach = []
    danh_sach.append(item)
    return danh_sach


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 01_05: HÀM, QUY CHUẨN THAM SỐ VÀ TYPE HINTS HIỆN ĐẠI")
    print("=" * 70)

    # 0. Demo Type Hints cơ bản
    print("\n--- 0. TYPE HINTS CĂN BẢN VÀ UNION TYPES ---")
    bmi = tinh_chi_so_bmi(68.5, 1.72)
    print(f"--- INPUT --- : can_nang_kg=68.5, chieu_cao_m=1.72")
    print(f"--- OUTPUT ---: BMI = {bmi:.2f}")

    ho_so1 = tao_ho_so(1001, "Nhân viên mới")
    ho_so2 = tao_ho_so("NV-2002")
    print(f"Hồ sơ 1 (ID int): {ho_so1}")
    print(f"Hồ sơ 2 (ID str, ghi_chu mặc định None): {ho_so2}")

    tong = cong_hai_so_nghiem_ngat(15, 25)
    print(f"Cộng nghiêm ngặt: 15 + 25 = {tong}")

    # 1. Demo Hàm Generic chuẩn PEP 695
    print("\n--- 1. HÀM GENERIC PYTHON 3.12+ (PEP 695) ---")
    diem_thi: list[float] = [8.5, 9.0, 7.5, 10.0]
    print(f"--- INPUT --- : {diem_thi}")
    dtb = tinh_trung_binh(diem_thi)
    print(f"--- OUTPUT ---: Điểm trung bình = {dtb:.2f}")

    # 2. Demo Tham số vị trí và tham số bắt buộc đặt tên
    print("\n--- 2. THAM SỐ VỊ TRÍ CHỈ ĐỊNH (/) VÀ BẮT BUỘC ĐẶT TÊN (*) ---")
    # ip, port phải truyền dạng vị trí; timeout, ma_hoa bắt buộc phải có tên
    print("--- INPUT --- : ip='192.168.1.1', port=8080, che_do='HTTP', timeout=15, ma_hoa=True")
    ket_noi = cau_hinh_ket_noi("192.168.1.1", 8080, "HTTP", timeout=15, ma_hoa=True)
    print("--- OUTPUT ---:")
    for k, v in ket_noi.items():
        print(f"   {k:<12}: {v}")

    # 3. Demo *args và **kwargs
    print("\n--- 3. LINH HOẠT VỚI *ARGS VÀ **KWARGS ---")
    print("--- INPUT --- : su_kien='UserLogin', 'IP: 10.0.0.1', 'Device: Mac', user_id=402, status='SUCCESS'")
    log_output = ghi_nhat_ky(
        "UserLogin",
        "IP: 10.0.0.1", "Device: Mac",
        user_id=402, status="SUCCESS"
    )
    print(f"--- OUTPUT ---: {log_output}")

    # 4. Lưu ý về Mutable Default Arguments
    print("\n--- 4. CẠM BẪY GIÁ TRỊ MẶC ĐỊNH KHẢ BIẾN (MUTABLE DEFAULTS) ---")
    ds1 = them_vao_danh_sach(1)
    ds2 = them_vao_danh_sach(2)
    print(f"--- OUTPUT ---: ds1 = {ds1}, ds2 = {ds2} (Độc lập và cách ly vùng nhớ an toàn)")

    # 5. Demo Type Hints nâng cao
    print("\n--- 5. TYPE HINTS NÂNG CAO (FINAL, TYPEDDICT, LITERAL, CALLABLE, ANY, SELF) ---")
    sp: HoSoSanPham = {"ma_sp": "SP01", "gia_ban": 200_000.0, "con_hang": True}
    gia_moi = xu_ly_gia(sp, "GIAM_GIA", lambda g: g * 0.85)
    print(f"API {PHIEN_BAN_API} | Giá sau giảm của {sp['ma_sp']}: {gia_moi:,.0f} đ")
    ghi_log_tho({"event": "check_price", "ok": True})
    cau_hinh = CauHinhBuilder().dat("env", "prod").dat("region", "ap-southeast-1")
    print(f"Builder Self chaining: {cau_hinh.tham_so}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


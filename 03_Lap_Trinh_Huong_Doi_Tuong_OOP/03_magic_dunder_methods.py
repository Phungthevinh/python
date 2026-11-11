"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 03_magic_dunder_methods.py
Tags: #dunder_methods #magic_methods #operator_overloading #repr_str #total_ordering #bool #callable
Cấp độ: Trung cấp đến Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt `__str__` (hiển thị thân thiện cho người dùng) và `__repr__` (minh bạch cho lập trình viên, dùng trong List/Dict).
2. Hiểu cơ chế fallback: Python dùng `__repr__` thay cho `__str__`, nhưng không có chiều ngược lại.
3. Tự động hóa toán tử so sánh (`<, <=, >, >=`) bằng `@functools.total_ordering`.
4. Nạp chồng toán tử số học: `+` (__add__), `*` (__mul__), `abs()` (__abs__).
5. Biến đổi đối tượng thành Container: `len()` (__len__), `obj[i]` (__getitem__), `in` (__contains__).
6. Xác định tính Đúng/Sai (Truthy/Falsy) với `__bool__` và gọi đối tượng như hàm với `__call__`.
"""

from functools import total_ordering


class NguoiDung:
    """Lớp minh họa sự khác biệt sâu sắc giữa __str__ và __repr__."""
    def __init__(self, ten: str, vai_tro: str) -> None:
        self.ten = ten
        self.vai_tro = vai_tro

    # __str__: Thân thiện cho người dùng cuối khi in trực tiếp print(obj)
    def __str__(self) -> str:
        return f"{self.ten} ({self.vai_tro})"

    # __repr__: Rõ ràng, không mập mờ, dùng khi in trong List/Dict hoặc debug
    def __repr__(self) -> str:
        return f"NguoiDung(ten='{self.ten}', vai_tro='{self.vai_tro}')"


@total_ordering
class SanPham:
    """Lớp minh họa nạp chồng toán tử so sánh với @total_ordering."""
    def __init__(self, ten: str, gia: float) -> None:
        self.ten = ten
        self.gia = float(gia)

    def __repr__(self) -> str:
        return f"SanPham(ten='{self.ten}', gia={self.gia:,.0f}đ)"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SanPham):
            return False
        return self.gia == other.gia

    def __lt__(self, other: "SanPham") -> bool:
        if not isinstance(other, SanPham):
            return NotImplemented
        return self.gia < other.gia
    # Nhờ @total_ordering, <=, >, >= tự động được kích hoạt!


class Vector2D:
    """Lớp biểu diễn vector toán học trong không gian 2 chiều."""
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar: float | int) -> "Vector2D":
        return Vector2D(self.x * scalar, self.y * scalar)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


class GioHang:
    """Lớp đóng giả cấu trúc Container, hỗ trợ __bool__ và gọi như hàm (__call__)."""
    def __init__(self) -> None:
        self._san_pham: list[str] = []

    def them(self, ten: str) -> None:
        self._san_pham.append(ten)

    def __len__(self) -> int:
        return len(self._san_pham)

    def __getitem__(self, index: int) -> str:
        return self._san_pham[index]

    def __contains__(self, item: str) -> bool:
        return item in self._san_pham

    # Đánh giá truthy/falsy trong câu lệnh if gio_hang:
    def __bool__(self) -> bool:
        return len(self._san_pham) > 0

    def __call__(self, voucher: str) -> str:
        return f"Áp dụng thành công mã voucher: '{voucher}' cho giỏ hàng gồm {len(self._san_pham)} món đồ!"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_03: MAGIC METHODS (DUNDER METHODS) TOÀN DIỆN")
    print("=" * 70)

    # 1. So sánh __str__ vs __repr__
    print("\n--- 1. PHÂN BIỆT __STR__ VS __REPR__ VÀ CẠM BẪY IN LIST ---")
    u1 = NguoiDung("Nguyễn Văn An", "Quản trị viên")
    u2 = NguoiDung("Trần Thị Bình", "Khách hàng")

    print(f"  * print(u1) [gọi __str__]         : {u1}")
    print(f"  * repr(u1)  [gọi __repr__]        : {repr(u1)}")
    print(f"  * print([u1, u2]) [in trong List] : {[u1, u2]}")
    print("    (Chú ý: Danh sách luôn gọi __repr__ của từng phần tử, không gọi __str__!)")

    # 2. Toán tử so sánh với @total_ordering
    print("\n--- 2. NẠP CHỒNG SO SÁNH VỚI @TOTAL_ORDERING ---")
    sp_chuot = SanPham("Chuột Gaming", 500_000)
    sp_phim = SanPham("Bàn phím cơ", 1_500_000)

    print(f"  * So sánh bằng (==)        : sp_chuot == sp_phim -> {sp_chuot == sp_phim}")
    print(f"  * So sánh nhỏ hơn (<)      : sp_chuot < sp_phim  -> {sp_chuot < sp_phim}")
    print(f"  * Tự động suy luận (> )    : sp_chuot > sp_phim  -> {sp_chuot > sp_phim}")
    print(f"  * Tự động suy luận (<=)    : sp_chuot <= sp_phim -> {sp_chuot <= sp_phim}")

    # 3. Nạp chồng toán tử số học với Vector2D
    print("\n--- 3. TOÁN TỬ SỐ HỌC VỚI VECTOR2D ---")
    v1 = Vector2D(2, 3)
    v2 = Vector2D(4, 5)

    print(f"  * v1 + v2 (Phép cộng vector) : {v1 + v2}")
    print(f"  * v1 * 3  (Nhân với số thực) : {v1 * 3}")
    print(f"  * Độ dài vector abs(v1)      : {abs(v1):.2f}")

    # 4. Container Emulation, __bool__ và __call__
    print("\n--- 4. CONTAINER PROTOCOL, __BOOL__ VÀ CALLABLE INSTANCE ---")
    gio = GioHang()
    print(f"  * Giỏ hàng mới tạo có rỗng không? bool(gio) = {bool(gio)}")

    for sp in ["Bàn phím cơ", "Chuột không dây", "Màn hình 4K"]:
        gio.them(sp)

    print(f"  * Sau khi thêm hàng, bool(gio) = {bool(gio)}")
    print(f"  * len(gio)             : {len(gio)} món")
    print(f"  * gio[1] (lấy index 1) : {gio[1]}")
    print(f"  * 'Màn hình 4K' in gio : {'Màn hình 4K' in gio}")
    print(f"  * Gọi gio('GIAM50K')   : {gio('GIAM50K')}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


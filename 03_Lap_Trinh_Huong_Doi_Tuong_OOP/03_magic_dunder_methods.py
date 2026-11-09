"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 03_Lap_Trinh_Huong_Doi_Tuong_OOP
Bài học: 03_magic_dunder_methods.py
Tags: #dunder_methods #magic_methods #operator_overloading #repr_str #callable
Cấp độ: Trung cấp đến Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt `__str__` (hiển thị thân thiện cho người dùng) và `__repr__` (minh bạch cho lập trình viên).
2. Nạp chồng toán tử (Operator Overloading): `+` (__add__), `==` (__eq__), `<` (__lt__).
3. Biến đổi đối tượng thành Container: `len()` (__len__), `obj[i]` (__getitem__), `in` (__contains__).
4. Biến đổi đối tượng thành hàm có thể gọi trực tiếp với `__call__`.
"""


class Vector2D:
    """Lớp biểu diễn vector toán học trong không gian 2 chiều."""
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    # __repr__: Định dạng rõ ràng cho việc debug (có thể copy chạy lại)
    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"

    # __str__: Định dạng đẹp khi dùng print()
    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    # Nạp chồng toán tử cộng (+)
    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    # Nạp chồng toán tử nhân số vô hướng (*)
    def __mul__(self, scalar: float | int) -> "Vector2D":
        return Vector2D(self.x * scalar, self.y * scalar)

    # Nạp chồng toán tử so sánh bằng (==)
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    # Nạp chồng toán tử độ dài vector
    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


class GioHang:
    """Lớp đóng giả cấu trúc Container và hỗ trợ gọi như hàm (__call__)."""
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

    # Cho phép gọi đối tượng: gio_hang("tên_mã_giảm_giá")
    def __call__(self, voucher: str) -> str:
        return f"Áp dụng thành công mã voucher: '{voucher}' cho giỏ hàng gồm {len(self._san_pham)} món đồ!"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 03_03: MAGIC METHODS (DUNDER METHODS) TRONG PYTHON")
    print("=" * 70)

    # 1. Nạp chồng toán tử số học
    print("\n--- 1. TOÁN TỬ VỚI VECTOR2D ---")
    v1 = Vector2D(2, 3)
    v2 = Vector2D(4, 5)

    print("--- INPUT ---")
    print(f"v1 = {repr(v1)}, v2 = {repr(v2)}")

    print("--- OUTPUT ---")
    print(f"v1 + v2 (Phép cộng vector) : {v1 + v2}")
    print(f"v1 * 3  (Nhân với số thực) : {v1 * 3}")
    print(f"Độ dài vector abs(v1)      : {abs(v1):.2f}")
    print(f"So sánh v1 == v2           : {v1 == v2}")

    # 2. Container Emulation và __call__
    print("\n--- 2. CONTAINER PROTOCOL VÀ CALLABLE INSTANCE ---")
    gio = GioHang()
    for sp in ["Bàn phím cơ", "Chuột không dây", "Màn hình 4K"]:
        gio.them(sp)

    print("--- INPUT ---: Thêm 3 sản phẩm vào giỏ hàng")
    print("--- OUTPUT ---:")
    print(f"  * len(gio)          : {len(gio)} món")
    print(f"  * gio[1] (lấy index): {gio[1]}")
    print(f"  * 'Màn hình 4K' in gio: {'Màn hình 4K' in gio}")
    print(f"  * Gọi gio('GIAM50K'): {gio('GIAM50K')}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


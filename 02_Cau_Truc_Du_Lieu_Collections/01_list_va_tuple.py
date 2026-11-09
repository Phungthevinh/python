"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 01_list_va_tuple.py
Tags: #list #tuple #slicing #unpacking #mutability #sorting
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt sâu sắc giữa List (Khả biến - Mutable) và Tuple (Bất biến - Immutable).
2. Làm chủ kỹ thuật cắt mảng (Slicing): `[start:stop:step]` và đảo ngược mảng `[::-1]`.
3. Kỹ thuật Unpacking (giải nén giá trị) với dấu sao `*rest`.
4. Sắp xếp tùy biến với tham số `key=lambda` trong `sort()` và `sorted()`.
"""


def demo_list_thao_tac() -> None:
    """
    Minh họa các phương thức cốt lõi và kỹ thuật Slicing trên List.
    """
    print("\n--- 1. LIST: KHẢ BIẾN VÀ KỸ THUẬT SLICING ---")
    
    # Input
    ds: list[int] = [10, 20, 30, 40, 50, 60, 70, 80]
    print("--- INPUT ---")
    print(f"Danh sách gốc ds = {ds}")

    print("--- OUTPUT ---")
    print(f"Lấy phần tử đầu (index 0)     : {ds[0]}")
    print(f"Lấy phần tử cuối (index -1)    : {ds[-1]}")
    print(f"Cắt từ vị trí 2 đến 5 (ds[2:6]): {ds[2:6]}")
    print(f"Lấy nhảy cóc bước 2 (ds[::2])  : {ds[::2]}")
    print(f"Đảo ngược danh sách (ds[::-1]) : {ds[::-1]}")

    # Thao tác làm thay đổi List tại chỗ (In-place mutation)
    ds.append(90)
    ds.insert(2, 25)
    da_lay = ds.pop()
    print(f"Sau khi append(90), insert(2, 25), pop() -> Lấy ra: {da_lay}")
    print(f"Danh sách hiện tại: {ds}")


def demo_tuple_va_unpacking() -> None:
    """
    Minh họa tính bất biến của Tuple và cơ chế Unpacking mạnh mẽ.
    """
    print("\n--- 2. TUPLE VÀ KỸ THUẬT UNPACKING HIỆN ĐẠI ---")
    
    # Input
    toa_do: tuple[int, int, str] = (100, 200, "Điểm A")
    danh_sach_diem = (10, 8, 9, 7, 6, 10, 9)

    print("--- INPUT ---")
    print(f"toa_do = {toa_do}")
    print(f"danh_sach_diem = {danh_sach_diem}")

    print("--- OUTPUT ---")
    # Giải nén cơ bản
    x, y, nhan = toa_do
    print(f"Giải nén tọa độ: x={x}, y={y}, nhãn='{nhan}'")

    # Giải nén mở rộng với dấu sao * (Extended Unpacking)
    diem_dau, *diem_giua, diem_cuoi = danh_sach_diem
    print(f"Điểm đầu tiên  : {diem_dau}")
    print(f"Các điểm ở giữa: {diem_giua} (Tự động thu gom thành List)")
    print(f"Điểm cuối cùng : {diem_cuoi}")


def demo_sap_xep_tuy_bien() -> None:
    """
    Minh họa sắp xếp với hàm key lambda.
    """
    print("\n--- 3. SẮP XẾP TÙY BIẾN VỚI SORTED() VÀ KEY ---")
    sinh_vien = [
        {"ten": "Minh", "tuoi": 21, "gpa": 3.8},
        {"ten": "Lan",  "tuoi": 19, "gpa": 3.95},
        {"ten": "Huy",  "tuoi": 22, "gpa": 3.2},
    ]

    print("--- INPUT ---")
    for sv in sinh_vien:
        print(f"  * {sv}")

    print("--- OUTPUT ---")
    # Sắp xếp theo GPA giảm dần
    sv_theo_gpa = sorted(sinh_vien, key=lambda s: s["gpa"], reverse=True)
    print("Danh sách xếp theo GPA giảm dần:")
    for sv in sv_theo_gpa:
        print(f"  -> {sv['ten']:<6} | GPA: {sv['gpa']}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_01: CẤU TRÚC DANH SÁCH (LIST) VÀ BỘ (TUPLE)")
    print("=" * 70)
    demo_list_thao_tac()
    demo_tuple_va_unpacking()
    demo_sap_xep_tuy_bien()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


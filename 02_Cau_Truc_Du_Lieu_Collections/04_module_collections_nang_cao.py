"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 04_module_collections_nang_cao.py
Tags: #collections #counter #defaultdict #deque #namedtuple #chainmap
Cấp độ: Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng `Counter` để thống kê tần suất xuất hiện và tìm Top N phần tử nhiều nhất.
2. Sử dụng `defaultdict` để gom nhóm dữ liệu tự động mà không phát sinh KeyError.
3. Tối ưu cấu trúc hàng đợi (FIFO/LIFO) với `deque` đạt tốc độ O(1) cho cả hai đầu.
4. Quản lý cấu hình nhiều tầng (Multi-layered config) với `ChainMap`.
"""

from collections import Counter, defaultdict, deque, ChainMap, namedtuple


def demo_counter() -> None:
    """
    Minh họa Counter: Đếm tần suất từ và tìm các từ khóa phổ biến nhất.
    """
    print("\n--- 1. COLLECTIONS.COUNTER (THỐNG KÊ TẦN SUẤT) ---")
    van_ban = "python rust python golang python rust c++ javascript golang"
    tu_danh_sach = van_ban.split()

    print("--- INPUT ---")
    print(f"Danh sách từ: {tu_danh_sach}")

    print("--- OUTPUT ---")
    dem_tu = Counter(tu_danh_sach)
    print(f"Từ điển tần suất: {dem_tu}")
    print(f"Top 2 ngôn ngữ xuất hiện nhiều nhất: {dem_tu.most_common(2)}")


def demo_defaultdict() -> None:
    """
    Minh họa defaultdict: Gom nhóm danh sách nhân viên theo phòng ban.
    """
    print("\n--- 2. COLLECTIONS.DEFAULTDICT (GOM NHÓM TỰ ĐỘNG) ---")
    danh_sach_nhan_su = [
        ("Kỹ thuật", "Huy"),
        ("Nhân sự", "Mai"),
        ("Kỹ thuật", "Nam"),
        ("Tài chính", "Hoa"),
        ("Kỹ thuật", "Phong")
    ]

    print("--- INPUT ---")
    for phong, ten in danh_sach_nhan_su:
        print(f"  * Phòng: {phong:<10} | Nhân viên: {ten}")

    print("--- OUTPUT ---")
    phong_ban_dict = defaultdict(list)
    for phong, ten in danh_sach_nhan_su:
        phong_ban_dict[phong].append(ten)

    print("Kết quả gom nhóm:")
    for phong, ds_ten in phong_ban_dict.items():
        print(f"  -> {phong:<10}: {', '.join(ds_ten)}")


def demo_deque_va_chainmap() -> None:
    """
    Minh họa deque giới hạn kích thước (Sliding window) và ChainMap gộp cấu hình.
    """
    print("\n--- 3. COLLECTIONS.DEQUE VÀ CHAINMAP ---")
    
    # 1. Deque với maxlen (bộ nhớ đệm trượt tự xoay vòng)
    hang_doi = deque(maxlen=3)
    print("--- INPUT (DEQUE) ---: Thêm liên tục 1, 2, 3, 4 vào deque(maxlen=3)")
    for i in [1, 2, 3, 4]:
        hang_doi.append(i)
    print(f"--- OUTPUT (DEQUE) ---: {list(hang_doi)} (Số 1 bị tự động đẩy ra khi tràn)")

    # 2. ChainMap: Thứ tự ưu tiên cấu hình
    print("\n--- INPUT (CHAINMAP) ---")
    cau_hinh_mac_dinh = {"theme": "light", "port": 8000, "debug": False}
    cau_hinh_file = {"port": 8080, "debug": True}
    cau_hinh_cli = {"port": 9000}

    print(f"Default : {cau_hinh_mac_dinh}")
    print(f"File    : {cau_hinh_file}")
    print(f"CLI args: {cau_hinh_cli}")

    # Ưu tiên: CLI > File > Default
    chain = ChainMap(cau_hinh_cli, cau_hinh_file, cau_hinh_mac_dinh)
    print("--- OUTPUT (CHAINMAP) ---")
    print(f"Port được chọn (ưu tiên CLI) : {chain['port']}")
    print(f"Debug được chọn (từ File)     : {chain['debug']}")
    print(f"Theme được chọn (từ Default)  : {chain['theme']}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_04: CÁC CẤU TRÚC DỮ LIỆU NÂNG CAO TRONG MODULE COLLECTIONS")
    print("=" * 70)
    demo_counter()
    demo_defaultdict()
    demo_deque_va_chainmap()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


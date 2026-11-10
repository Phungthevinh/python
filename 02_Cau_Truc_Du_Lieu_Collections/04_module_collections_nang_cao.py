"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 04_module_collections_nang_cao.py
Tags: #collections #counter #defaultdict #deque #namedtuple #chainmap #ordereddict
Cấp độ: Toàn diện
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng Counter: Thống kê tần suất, phép toán cộng trừ Counter, most_common.
2. Sử dụng defaultdict: Gom nhóm tự động và cạm bẫy tự tạo khóa khi đọc.
3. Làm chủ deque: Thao tác hai đầu O(1), appendleft, popleft, rotate, maxlen.
4. Sử dụng namedtuple: Cấu trúc nhẹ thay thế Class, _asdict, _replace.
5. Quản lý cấu hình nhiều tầng với ChainMap.
"""

from collections import Counter, defaultdict, deque, ChainMap, namedtuple


def demo_counter() -> None:
    print("\n--- 1. COLLECTIONS.COUNTER (MÁY ĐẾM & PHÉP TOÁN TẬP HỢP) ---")
    kho_1 = Counter(tao=5, cam=3, xoai=2)
    kho_2 = Counter(tao=2, cam=4, chuoi=6)
    print(f"Kho 1: {kho_1}")
    print(f"Kho 2: {kho_2}")

    # 1. Phép cộng và trừ Counter
    tong_kho = kho_1 + kho_2
    hieu_kho = kho_1 - kho_2
    print(f"  * Tổng tồn kho (kho_1 + kho_2): {tong_kho}")
    print(f"  * Kho 1 dư hơn kho 2 (kho_1 - kho_2): {hieu_kho}")

    # 2. most_common(n): Top n món nhiều nhất
    print(f"  * Top 2 món nhiều nhất: {tong_kho.most_common(2)}")


def demo_defaultdict() -> None:
    print("\n--- 2. COLLECTIONS.DEFAULTDICT (GOM NHÓM & CẠM BẪY ĐỌC) ---")
    nhan_su = [
        ("Kỹ thuật", "Huy"),
        ("Nhân sự", "Mai"),
        ("Kỹ thuật", "Nam"),
    ]
    phong_dict = defaultdict(list)
    for phong, ten in nhan_su:
        phong_dict[phong].append(ten)

    print(f"Gom nhóm nhân sự: {dict(phong_dict)}")

    # ⚠️ Cạm bẫy: Chỉ đọc một khóa chưa có cũng làm nó tự sinh ra trong dict!
    print(f"Đọc phòng chưa có phong_dict['Bán hàng']: {phong_dict['Bán hàng']}")
    print(f"Dict sau khi bị tự sinh khóa: {dict(phong_dict)}")


def demo_deque_toan_dien() -> None:
    print("\n--- 3. COLLECTIONS.DEQUE (HÀNG ĐỢI HAI ĐẦU SIÊU TỐC) ---")
    d = deque([10, 20, 30])
    print(f"Deque ban đầu: {d}")

    # Thao tác ở đầu (left) với O(1)
    d.appendleft(5)
    print(f"Sau appendleft(5) : {d}")
    da_lay = d.popleft()
    print(f"Sau popleft() -> {da_lay}: {d}")

    # Xoay vòng (Rotate): dịch chuyển phần tử theo vòng tròn
    d.rotate(1) # Dịch sang phải 1 bước: 30 lên đầu
    print(f"Sau rotate(1)     : {d}")

    # maxlen: Cửa sổ trượt tự đẩy phần tử cũ ra
    cua_so = deque(maxlen=3)
    for i in [1, 2, 3, 4, 5]:
        cua_so.append(i)
    print(f"Cửa sổ trượt maxlen=3 với [1..5]: {list(cua_so)}")


def demo_namedtuple_va_chainmap() -> None:
    print("\n--- 4. NAMEDTUPLE VÀ CHAINMAP ---")
    # 1. namedtuple: Tạo kiểu dữ liệu nhẹ có tên trường
    ToaDo = namedtuple("ToaDo", ["x", "y", "ten"])
    diem_a = ToaDo(10, 20, "Trạm A")
    print(f"Điểm A: {diem_a}")
    print(f"  * Truy cập theo tên: diem_a.x = {diem_a.x}, diem_a.ten = {diem_a.ten}")
    print(f"  * Truy cập theo index: diem_a[0] = {diem_a[0]}")
    # _replace tạo bản sao mới với giá trị thay đổi
    diem_b = diem_a._replace(x=99)
    print(f"  * Sau _replace(x=99): {diem_b}")

    # 2. ChainMap: Gom nhiều tầng cấu hình
    mac_dinh = {"port": 8000, "debug": False, "theme": "light"}
    file_cfg = {"port": 8080, "debug": True}
    cli_args = {"port": 9000}

    # Ưu tiên: CLI > File > Mặc định
    cau_hinh = ChainMap(cli_args, file_cfg, mac_dinh)
    print(f"\nChainMap chọn port (ưu tiên CLI): {cau_hinh['port']}")
    print(f"ChainMap chọn debug (ưu tiên File): {cau_hinh['debug']}")
    print(f"ChainMap chọn theme (từ Mặc định): {cau_hinh['theme']}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_04: CÁC CẤU TRÚC DỮ LIỆU NÂNG CAO TRONG MODULE COLLECTIONS")
    print("=" * 70)
    demo_counter()
    demo_defaultdict()
    demo_deque_toan_dien()
    demo_namedtuple_va_chainmap()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

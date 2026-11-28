"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 02_dictionary_va_set.py
Tags: #dict #set #frozenset #hash_table #dict_merge #set_operations #collections
Cấp độ: Toàn diện
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu nguyên lý Bảng băm (Hash Table) đằng sau Dictionary và Set (O(1)).
2. Nắm trọn bộ phương thức Dictionary: get, keys, values, items, pop, setdefault, update, gộp |.
3. Làm chủ Set và Frozenset: add, remove vs discard, phép toán đại số tập hợp (&, |, -, ^).
4. Nhận diện các cạm bẫy kinh điển: {} là dict rỗng, bẫy sửa dict khi đang lặp for.
"""


def demo_dictionary_toan_dien() -> None:
    print("\n--- 1. TỪ ĐIỂN (DICTIONARY): PHƯƠNG THỨC VÀ HỢP NHẤT ---")
    sinh_vien = {"ten": "An", "tuoi": 20, "lop": "12A"}
    print(f"Từ điển ban đầu: {sinh_vien}")

    # 1. Thêm mới & Cập nhật trực tiếp bằng d[key] = value
    sinh_vien["email"] = "an@example.com"  # Khóa mới -> Thêm vào
    sinh_vien["tuoi"] = 21                 # Khóa đã có -> Ghi đè (20 -> 21)
    print(f"  * Sau gán d[key] = val   : {sinh_vien}")

    # 2. Truy xuất an toàn với .get() và chèn không ghi đè với .setdefault()
    print(f"  * .get('diem', 0.0)      : {sinh_vien.get('diem', 0.0)}")
    # setdefault: Nếu chưa có thì chèn giá trị mặc định, nếu có rồi thì giữ nguyên
    sinh_vien.setdefault("ten", "Bình")    # 'ten' đã có -> giữ nguyên "An"
    sinh_vien.setdefault("diem", 8.5)      # 'diem' chưa có -> thêm 8.5
    print(f"  * Sau setdefault('diem') : {sinh_vien}")

    # 3. Cập nhật hàng loạt tại chỗ (in-place) với .update() và |=
    sinh_vien.update({"diem": 9.0}, que_quan="Hà Nội")  # Sửa trực tiếp, trả về None
    sinh_vien |= {"hoc_bong": True}                     # Toán tử |= (PEP 584) sửa tại chỗ
    print(f"  * Sau .update() và |=    : {sinh_vien}")

    # 4. Duyệt keys, values, items
    print("  * Duyệt .items():")
    for k, v in sinh_vien.items():
        print(f"      - {k:<9}: {v}")

    # 5. pop(key) và popitem()
    lop = sinh_vien.pop("lop")
    print(f"  * Sau pop('lop') lấy ra '{lop}': {sinh_vien}")

    # 6. Hợp nhất TẠO DICT MỚI với toán tử | (PEP 584) — không làm thay đổi dict gốc
    bo_sung = {"que_quan": "Đà Nẵng", "tuoi": 22}
    gop = sinh_vien | bo_sung  # Bên phải ghi đè bên trái, trả về dict mới
    print(f"  * Hợp nhất tạo mới (|)   : {gop}")

    # 7. frozendict (PEP 814 - Python 3.15+): Từ điển bất biến & hashable
    cau_hinh_dong_bang = frozendict({"host": "localhost", "port": 8080})
    cache = {cau_hinh_dong_bang: "OK"}
    print(f"  * frozendict làm khóa Dict (PEP 814): {cache[cau_hinh_dong_bang]} | {cau_hinh_dong_bang}")


def demo_tap_hop_va_frozenset() -> None:
    print("\n--- 2. TẬP HỢP (SET) VÀ FROZENSET BẤT BIẾN ---")
    # Bẫy khởi tạo tập hợp rỗng
    rong_la_dict = {}
    rong_la_set = set()
    print(f"type({{}})    = {type(rong_la_dict).__name__} (⚠️ Là Dict rỗng!)")
    print(f"type(set()) = {type(rong_la_set).__name__} (✅ Mới là Set rỗng)")

    # Thao tác add, discard, remove
    s = {"Python", "Java", "C++"}
    s.add("Rust")
    # discard an toàn: không ném lỗi nếu phần tử không tồn tại
    s.discard("Golang") # Không bị văng lỗi
    s.remove("Java")    # Xóa Java
    print(f"Tập hợp sau chỉnh sửa: {s}")

    # Phép toán tập hợp
    backend = {"Python", "PostgreSQL", "Docker", "Redis"}
    frontend = {"HTML", "CSS", "JavaScript", "Docker"}
    print(f"  * Giao (&)       : {backend & frontend}")
    print(f"  * Hội (|)        : {backend | frontend}")
    print(f"  * Hiệu (-)       : {backend - frontend}")
    print(f"  * Hiệu đối xứng : {backend ^ frontend}")

    # Frozenset: Tập hợp đóng băng bất biến (làm khóa Dict được)
    fs = frozenset(["read", "write"])
    phan_quyen = {fs: "Toàn quyền quản trị viên"}
    print(f"Frozenset làm khóa Dict thành công: {phan_quyen}")


def demo_cam_bay_sua_dict_khi_lap() -> None:
    print("\n--- 3. CẠM BẪY SỬA DICT KHI ĐANG DUYỆT VÒNG LẶP ---")
    d = {"a": 1, "b": 2, "c": 3, "d": 4}

    # Bẫy: Nếu duyệt trực tiếp for k in d: d.pop(k) -> RuntimeError: dictionary changed size during iteration
    # Cách sửa chuẩn: Duyệt trên danh sách khóa sao chép list(d.keys())
    print(f"Dict gốc trước khi xóa phần tử chẵn: {d}")
    for k in list(d.keys()):
        if d[k] % 2 == 0:
            del d[k]
    print(f"Dict sau khi xóa an toàn           : {d}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_02: TỪ ĐIỂN (DICT) VÀ TẬP HỢP (SET)")
    print("=" * 70)
    demo_dictionary_toan_dien()
    demo_tap_hop_va_frozenset()
    demo_cam_bay_sua_dict_khi_lap()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

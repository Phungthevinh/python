"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 01_list_va_tuple.py
Tags: #list #tuple #slicing #unpacking #mutability #sorting #collections
Cấp độ: Toàn diện
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Phân biệt sâu sắc giữa List (Khả biến - Mutable) và Tuple (Bất biến - Immutable).
2. Nắm trọn bộ 11 phương thức của List và các thao tác trên Tuple.
3. Kỹ thuật cắt lát mảng (Slicing): [start:stop:step] và đảo ngược [::-1].
4. Kỹ thuật Extended Unpacking với dấu sao *rest.
5. Nhận diện các cạm bẫy kinh điển: Tuple 1 phần tử, vừa duyệt vừa xóa, Tuple chứa List.
"""


def demo_list_toan_dien() -> None:
    print("\n--- 1. BẢNG PHƯƠNG THỨC TOÀN TẬP CỦA LIST ---")
    trai_cay = ["táo", "chuối"]
    print(f"Ban đầu: {trai_cay}")

    # 1. append(x): Thêm 1 phần tử vào cuối
    trai_cay.append("cam")
    print(f"Sau append('cam')      : {trai_cay}")

    # 2. extend(iterable): Ghép nhiều phần tử từ danh sách khác
    trai_cay.extend(["xoài", "ổi"])
    print(f"Sau extend(['xoài', 'ổi']): {trai_cay}")

    # 3. insert(i, x): Chèn vào vị trí bất kỳ
    trai_cay.insert(1, "nho")
    print(f"Sau insert(1, 'nho')   : {trai_cay}")

    # 4. remove(x): Xóa phần tử đầu tiên khớp giá trị
    trai_cay.remove("chuối")
    print(f"Sau remove('chuối')    : {trai_cay}")

    # 5. pop(i): Rút và trả về phần tử tại vị trí i (mặc định là cuối)
    mon_cuoi = trai_cay.pop()
    print(f"Sau pop() lấy ra '{mon_cuoi}': {trai_cay}")

    # 6. index(x) & count(x)
    print(f"Vị trí của 'táo'       : {trai_cay.index('táo')}")
    print(f"Số lần 'nho' xuất hiện : {trai_cay.count('nho')}")

    # 7. reverse(): Đảo ngược tại chỗ
    trai_cay.reverse()
    print(f"Sau reverse()          : {trai_cay}")

    # 8. sort(): Sắp xếp tại chỗ (trả về None)
    trai_cay.sort()
    print(f"Sau sort() chữ cái     : {trai_cay}")

    # 9. copy() & clear(): Tạo bản sao nông và xóa sạch danh sách
    ban_sao = trai_cay.copy()
    ban_sao.clear()
    print(f"Bản sao sau clear()    : {ban_sao} (List gốc vẫn giữ nguyên: {trai_cay})")


def demo_slicing_va_unpacking() -> None:
    print("\n--- 2. SLICING VÀ EXTENDED UNPACKING ---")
    ds = [10, 20, 30, 40, 50, 60, 70, 80]
    print(f"Danh sách gốc ds = {ds}")
    print(f"  * ds[2:6] (index 2..5)     : {ds[2:6]}")
    print(f"  * ds[::2] (nhảy cóc 2 bước): {ds[::2]}")
    print(f"  * ds[::-1] (đảo ngược)     : {ds[::-1]}")
    print(f"  * ds[-3:] (3 số cuối)      : {ds[-3:]}")

    # Extended Unpacking
    diem_so = (10, 9, 8, 7, 6, 9)
    dau, *giua, cuoi = diem_so
    print(f"\nUnpacking điểm số: đầu={dau}, giữa={giua}, cuối={cuoi}")

    # Giải nén phần tử vào List mới với dấu * (PEP 448)
    target_word = "apple"
    distractors = ["banana", "cherry", "orange"]
    loi = [target_word, distractors]
    chosen_words = [target_word, *distractors]
    print(f"Không có * (list lồng nhau): {loi}")
    print(f"Có dấu * (list phẳng)      : {chosen_words}")


def demo_tuple_dac_biet() -> None:
    print("\n--- 3. TUPLE: ĐẶC TÍNH BẤT BIẾN VÀ BẪY TUPLE 1 PHẦN TỬ ---")
    # Bẫy tuple 1 phần tử
    khong_phai_tuple = (5)
    la_tuple = (5,)
    print(f"type((5))  = {type(khong_phai_tuple).__name__} (Không có dấu phẩy -> int)")
    print(f"type((5,)) = {type(la_tuple).__name__} (Có dấu phẩy -> tuple)")

    # Tuple chứa List bên trong (Hiện tượng đặc biệt)
    t = ([1, 2], "cố định")
    print(f"\nTuple ban đầu: {t}")
    t[0].append(3) # Bản thân Tuple bất biến, nhưng List bên trong lại mutable!
    print(f"Sau khi t[0].append(3): {t}")


def demo_cam_bay_vua_duyet_vua_xoa() -> None:
    print("\n--- 4. CẠM BẪY VỪA DUYỆT VỪA XÓA LIST ---")
    # Lỗi khi xóa trên list đang duyệt (các số liên tiếp bị bỏ sót):
    so_sai = [1, 2, 2, 3, 4]
    for x in so_sai:
        if x == 2:
            so_sai.remove(x) # Con trỏ index nhảy cóc!
    print(f"Cách duyệt xóa SAI (bỏ sót số 2 thứ hai): {so_sai}")

    # Cách sửa chuẩn 1: Duyệt trên bản sao slice [:]
    so_dung = [1, 2, 2, 3, 4]
    for x in so_dung[:]:
        if x == 2:
            so_dung.remove(x)
    print(f"Cách sửa chuẩn 1 (duyệt trên so[:])        : {so_dung}")

    # Cách sửa chuẩn 2 (Pythonic nhất): List Comprehension
    so_goc = [1, 2, 2, 3, 4]
    so_loc = [x for x in so_goc if x != 2]
    print(f"Cách sửa chuẩn 2 (dùng Comprehension)     : {so_loc}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 02_01: CẤU TRÚC DANH SÁCH (LIST) VÀ BỘ KHÔNG ĐỔI (TUPLE)")
    print("=" * 70)
    demo_list_toan_dien()
    demo_slicing_va_unpacking()
    demo_tuple_dac_biet()
    demo_cam_bay_vua_duyet_vua_xoa()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

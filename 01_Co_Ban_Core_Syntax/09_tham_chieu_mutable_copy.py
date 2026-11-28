"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 09_tham_chieu_mutable_copy.py
Tags: #reference #mutable #immutable #is #id #copy #deepcopy
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu biến là "nhãn dán" gắn vào đối tượng.
2. Phân biệt is và ==, dùng id().
3. Phân biệt mutable/immutable, hàm sửa list gốc.
4. Tránh bẫy tham số mặc định mutable; dùng copy và deepcopy.
"""

import copy


def phan_1_nhan_dan():
    print("[PHẦN 1: BIẾN LÀ NHÃN DÁN]")
    a = [1, 2, 3]
    b = a                      # dán thêm nhãn b vào CÙNG một danh sách
    b.append(4)
    print(f"a = {a}, b = {b}")
    print(f"a is b: {a is b}, id giống nhau: {id(a) == id(b)}")

    x = 10
    y = x
    y = y + 1                  # số nguyên bất biến: y trỏ sang đối tượng mới
    print(f"x = {x}, y = {y}")


def phan_2_is_va_bang():
    print("\n[PHẦN 2: is VÀ ==]")
    p = [1, 2]
    q = [1, 2]
    print(f"p == q: {p == q} | p is q: {p is q}")
    r = None
    print(f"r is None: {r is None}")


def phan_3_mutable():
    print("\n[PHẦN 3: MUTABLE / IMMUTABLE]")
    chuoi = "abc"
    try:
        chuoi[0] = "z"
    except TypeError as e:
        print(f"Lỗi chuỗi: {e}")
    tup = (1, 2)
    try:
        tup[0] = 9
    except TypeError as e:
        print(f"Lỗi tuple: {e}")
    ds = [1, 2]
    ds[0] = 9
    print(f"list sửa được: {ds}")

    def them_so(lst):
        lst.append(99)             # sửa trực tiếp list gốc

    def them_so_an_toan(lst):
        return lst + [99]          # tạo list mới

    goc = [1, 2]
    them_so(goc)
    print(f"Sau them_so: {goc}")
    moi = them_so_an_toan(goc)
    print(f"them_so_an_toan -> moi={moi}, goc vẫn={goc}")


def them_mon_sai(mon, gio=[]):
    gio.append(mon)
    return gio


def them_mon_dung(mon, gio=None):
    if gio is None:
        gio = []
    gio.append(mon)
    return gio


def phan_4_tham_so_mac_dinh():
    print("\n[PHẦN 4: BẪY THAM SỐ MẶC ĐỊNH MUTABLE]")
    print(f"Sai : {them_mon_sai('phở')}")
    print(f"Sai : {them_mon_sai('bún')}")
    print(f"Đúng: {them_mon_dung('phở')}")
    print(f"Đúng: {them_mon_dung('bún')}")


def phan_5_copy():
    print("\n[PHẦN 5: COPY VÀ DEEPCOPY]")
    goc = [[1, 2], [3, 4]]
    nong = copy.copy(goc)
    sau = copy.deepcopy(goc)
    goc[0].append(99)
    print(f"goc  = {goc}")
    print(f"nông = {nong}   (list con vẫn dùng chung)")
    print(f"sâu  = {sau}   (bản sao độc lập)")
    ds = [1, 2, 3]
    ban_sao = ds[:]
    ban_sao.append(4)
    print(f"ds[:] -> ds={ds}, ban_sao={ban_sao}")
    hang = [[0] * 2] * 3
    hang[0][0] = 1
    print(f"Bẫy nhân list: {hang}")
    dung = [[0] * 2 for _ in range(3)]
    dung[0][0] = 1
    print(f"Cách đúng    : {dung}")


def main():
    print("=" * 70)
    print("BÀI 09: THAM CHIẾU, MUTABLE VÀ COPY")
    print("=" * 70)
    phan_1_nhan_dan()
    phan_2_is_va_bang()
    phan_3_mutable()
    phan_4_tham_so_mac_dinh()
    phan_5_copy()
    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 09!")
    print("=" * 70)


if __name__ == "__main__":
    main()

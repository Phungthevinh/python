"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 04_vong_lap_for_while.py
Tags: #loops #for #while #enumerate #zip_strict #break_continue #for_else
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Thành thạo vòng lặp `for` với `range()`.
2. Sử dụng các hàm phụ trợ hiệu năng cao: `enumerate()` và `zip(strict=True)`.
3. Nắm vững vòng lặp `while` và kỹ thuật tránh vòng lặp vô tận.
4. Điều khiển luồng lặp với `break`, `continue`.
5. Hiểu và áp dụng cấu trúc đặc thù `for ... else` trong bài toán tìm kiếm.
"""


def demo_for_va_phu_tro() -> None:
    """
    Minh họa vòng lặp for, enumerate và zip(strict=True).
    """
    print("\n--- 1. VÒNG LẶP FOR VỚI ENUMERATE VÀ ZIP ---")
    
    hoc_sinh = ["An", "Bình", "Chi"]
    diem_so = [9.0, 8.5, 9.5]

    print("--- INPUT ---")
    print(f"Danh sách học sinh: {hoc_sinh}")
    print(f"Danh sách điểm số : {diem_so}")

    print("--- OUTPUT ---")
    print("* Duyệt với enumerate (kèm số thứ tự từ 1):")
    for stt, ten in enumerate(hoc_sinh, start=1):
        print(f"   [{stt}] Học sinh: {ten}")

    print("\n* Kết hợp 2 danh sách song song với zip(..., strict=True):")
    # strict=True đảm bảo báo lỗi nếu độ dài 2 danh sách không bằng nhau
    for ten, diem in zip(hoc_sinh, diem_so, strict=True):
        print(f"   - {ten:<6} đạt điểm: {diem}")


def demo_while_va_dieu_khien() -> None:
    """
    Minh họa vòng lặp while với break và continue.
    """
    print("\n--- 2. VÒNG LẶP WHILE, BREAK VÀ CONTINUE ---")
    
    print("--- INPUT ---")
    print("Đếm từ 1 đến 10, bỏ qua số lẻ (continue) và dừng khi chạm 8 (break).")

    print("--- OUTPUT ---")
    dem = 0
    ket_qua = []
    while dem < 10:
        dem += 1
        if dem % 2 != 0:
            continue  # Bỏ qua các bước còn lại của lần lặp này
        if dem == 8:
            ket_qua.append(f"{dem} (GẶP 8 NÊN DỪNG NGAY BẰNG BREAK)")
            break
        ket_qua.append(str(dem))

    print(f"Chuỗi số thu được: {' -> '.join(ket_qua)}")


def demo_for_else_tim_kiem(so_can_tim: int, danh_sach: list[int]) -> str:
    """
    Minh họa cấu trúc `for ... else`: Khối `else` CHỈ chạy khi vòng for
    kết thúc tự nhiên mà KHÔNG bị ngắt bởi lệnh `break`.
    
    === BÀI TOÁN MINH HỌA ===
    INPUT: so_can_tim = 7, danh_sach = [2, 4, 6, 8, 10]
    OUTPUT: Thông báo không tìm thấy.
    """
    thong_bao = ""
    for vi_tri, phan_tu in enumerate(danh_sach):
        if phan_tu == so_can_tim:
            thong_bao = f"Tìm thấy số {so_can_tim} tại chỉ số (index) {vi_tri}!"
            break
    else:
        thong_bao = f"Đã duyệt hết danh sách nhưng KHÔNG tìm thấy số {so_can_tim}!"
    return thong_bao


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 01_04: CẤU TRÚC VÒNG LẶP FOR VÀ WHILE TRONG PYTHON")
    print("=" * 70)

    demo_for_va_phu_tro()
    demo_while_va_dieu_khien()

    print("\n--- 3. CẤU TRÚC ĐẶC BIỆT FOR ... ELSE TRONG TÌM KIẾM ---")
    tap_so = [10, 25, 42, 68, 99]

    # Test 1: Tìm số có trong mảng
    target_1 = 42
    print(f"\n[Test 1] INPUT: danh_sach = {tap_so}, target = {target_1}")
    print(f"--- OUTPUT ---: {demo_for_else_tim_kiem(target_1, tap_so)}")

    # Test 2: Tìm số không có trong mảng
    target_2 = 100
    print(f"\n[Test 2] INPUT: danh_sach = {tap_so}, target = {target_2}")
    print(f"--- OUTPUT ---: {demo_for_else_tim_kiem(target_2, tap_so)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

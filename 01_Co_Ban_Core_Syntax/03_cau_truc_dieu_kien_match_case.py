"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 01_Co_Ban_Core_Syntax
Bài học: 03_cau_truc_dieu_kien_match_case.py
Tags: #if_else #match_case #pattern_matching #guard #structural_matching
Cấp độ: Cơ bản đến Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Nắm vững rẽ nhánh điều kiện `if - elif - else` và biểu thức ba ngôi (Ternary Expression).
2. Làm chủ Cấu trúc so khớp mẫu (Structural Pattern Matching - PEP 634):
   - So khớp giá trị đơn lẻ (Literal patterns).
   - So khớp chuỗi tuần tự (Sequence patterns: [head, *tail]).
   - So khớp từ điển (Mapping patterns).
   - So khớp điều kiện bảo vệ (Guards: if condition).
"""

from dataclasses import dataclass


@dataclass
class LenhDieuKhien:
    hanh_dong: str
    toa_do: tuple[int, int]
    uu_tien: bool = False


def demo_if_else_co_ban(diem: float) -> str:
    """
    Minh họa if - elif - else và toán tử 3 ngôi (Ternary Operator).
    
    === BÀI TOÁN MINH HỌA ===
    INPUT: diem = 8.5
    OUTPUT: 'Giỏi'
    """
    # Toán tử 3 ngôi: <giá trị nếu đúng> if <điều kiện> else <giá trị nếu sai>
    trang_thai = "Đạt" if diem >= 5.0 else "Trượt"

    if diem >= 9.0:
        xep_loai = "Xuất sắc"
    elif diem >= 8.0:
        xep_loai = "Giỏi"
    elif diem >= 6.5:
        xep_loai = "Khá"
    elif diem >= 5.0:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"

    return f"Trạng thái: {trang_thai} | Xếp loại: {xep_loai}"


def demo_dieu_kien_ket_hop(tuoi: int, co_ve: bool, vai_tro: str) -> str:
    """
    Minh họa kết hợp nhiều điều kiện với and, or, not, in và all() / any().
    """
    if vai_tro == "banned":
        return "Từ chối: Tài khoản đang bị khóa."

    # Kết hợp nhiều điều kiện bằng 'and', 'or', 'not', và 'in'
    if (tuoi >= 18 and co_ve) or vai_tro in ("admin", "vip"):
        uu_dai = " (Kèm ưu đãi)" if not co_ve and vai_tro == "vip" else ""
        return f"Được phép vào cổng!{uu_dai}"

    if any([tuoi < 18, not co_ve]):
        return "Chưa đủ điều kiện (cần đủ 18 tuổi và có vé)."

    return "Không xác định"


def xu_ly_goi_tin_match_case(goi_tin: dict | list | LenhDieuKhien | str) -> str:
    """
    Sử dụng match-case để phân giải linh hoạt cấu trúc gói tin dữ liệu.
    """
    match goi_tin:
        # Trường hợp 1: So khớp chuỗi đơn giản & OR pattern (|)
        case "PING" | "HEALTH":
            return "PONG: Máy chủ hoạt động tốt!"

        # Trường hợp 2: So khớp cấu trúc danh sách tuần tự
        case ["MOVE", x, y]:
            return f"Lệnh di chuyển tới tọa độ ({x}, {y})"

        case ["BROADCAST", *tin_nhan]:
            return f"Phát sóng tin nhắn tới các node: {' '.join(tin_nhan)}"

        # Trường hợp 3: So khớp Dict (Mapping pattern) với điều kiện Guard (if)
        case {"loai": "auth", "user": ten_user, "role": "admin"}:
            return f"Đăng nhập quản trị viên: {ten_user} (Toàn quyền)"

        case {"loai": "auth", "user": ten_user} if ten_user != "":
            return f"Đăng nhập người dùng thường: {ten_user}"

        # Trường hợp 4: So khớp Đối tượng lớp (Class Pattern)
        case LenhDieuKhien(hanh_dong="STOP", uu_tien=True):
            return "CẢNH BÁO: DỪNG KHẨN CẤP TOÀN BỘ HỆ THỐNG!"

        case LenhDieuKhien(hanh_dong=action, toa_do=(x, y)):
            return f"Thực thi hành động '{action}' tại vị trí ({x}, {y})"

        # Trường hợp mặc định (Wildcard)
        case _:
            return f"Gói tin không nhận dạng được: {goi_tin}"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 01_03: CẤU TRÚC RẼ NHÁNH VÀ STRUCTURAL PATTERN MATCHING")
    print("=" * 70)

    # 1. Demo if-else
    print("\n--- 1. CÂU LỆNH ĐIỀU KIỆN IF - ELIF - ELSE ---")
    diem_thi = 8.5
    print(f"--- INPUT ---\nĐiểm thi: {diem_thi}")
    print(f"--- OUTPUT ---\n{demo_if_else_co_ban(diem_thi)}")

    # 1b. Demo điều kiện kết hợp and / or / not / in
    print("\n--- 1B. KẾT HỢP ĐIỀU KIỆN (AND / OR / NOT / IN) ---")
    print("tuoi=20, co_ve=True, vai_tro='guest' ->", demo_dieu_kien_ket_hop(20, True, "guest"))
    print("tuoi=16, co_ve=False, vai_tro='vip'  ->", demo_dieu_kien_ket_hop(16, False, "vip"))
    print("tuoi=17, co_ve=True, vai_tro='guest' ->", demo_dieu_kien_ket_hop(17, True, "guest"))

    # 2. Demo match-case
    print("\n--- 2. MATCH - CASE VỚI CÁC KIỂU DỮ LIỆU ĐA DẠNG ---")
    tap_du_lieu_test = [
        "PING",
        ["MOVE", 120, 350],
        ["BROADCAST", "Thông", "báo", "bảo", "trì"],
        {"loai": "auth", "user": "admin_root", "role": "admin"},
        {"loai": "auth", "user": "hoc_vien_101", "role": "member"},
        LenhDieuKhien(hanh_dong="STOP", toa_do=(0, 0), uu_tien=True),
        LenhDieuKhien(hanh_dong="ATTACK", toa_do=(45, 90), uu_tien=False),
        (999, "UNKNOWN")
    ]

    for idx, test_input in enumerate(tap_du_lieu_test, start=1):
        print(f"\n[Test case {idx}]")
        print(f"--- INPUT --- : {test_input}")
        output = xu_ly_goi_tin_match_case(test_input)
        print(f"--- OUTPUT ---: {output}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


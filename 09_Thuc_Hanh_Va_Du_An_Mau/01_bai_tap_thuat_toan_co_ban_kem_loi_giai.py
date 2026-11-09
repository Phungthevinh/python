"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 09_Thuc_Hanh_Va_Du_An_Mau
Bài học: 01_bai_tap_thuat_toan_co_ban_kem_loi_giai.py
Tags: #algorithms #two_sum #valid_parentheses #merge_intervals #top_k #lru_cache
Cấp độ: Luyện tập Thực hành
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Rèn luyện tư duy giải thuật với các bài toán phỏng vấn kinh điển.
2. Áp dụng phong cách viết code Python hiện đại, súc tích và tối ưu độ phức tạp thời gian O(n).
3. Minh họa trực quan dữ liệu đầu vào (INPUT) và kết quả đầu ra (OUTPUT).
"""

from collections import Counter


# --- BÀI TOÁN 1: TWO SUM (TỔNG HAI SỐ BẰNG TARGET) ---
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """
    Sử dụng bảng băm (Dict) đạt độ phức tạp thời gian O(n).
    """
    da_duyet: dict[int, int] = {}
    for i, num in enumerate(nums):
        so_can_tim = target - num
        if so_can_tim in da_duyet:
            return (da_duyet[so_can_tim], i)
        da_duyet[num] = i
    return None


# --- BÀI TOÁN 2: VALID PARENTHESES (KIỂM TRA DÃY NGOẶC HỢP LỆ) ---
def kiem_tra_ngoac_hop_le(s: str) -> bool:
    """
    Sử dụng ngăn xếp (Stack) kiểm tra đóng mở ngoặc O(n).
    """
    bang_ngoac = {")": "(", "}": "{", "]": "["}
    stack: list[str] = []

    for char in s:
        if char in bang_ngoac.values():
            stack.append(char)
        elif char in bang_ngoac:
            if not stack or stack.pop() != bang_ngoac[char]:
                return False
        else:
            # Bỏ qua các ký tự không phải ngoặc
            continue

    return len(stack) == 0


# --- BÀI TOÁN 3: MERGE INTERVALS (HỢP NHẤT CÁC KHOẢNG TRÙNG LẶP) ---
def hop_nhat_khoang(khoang: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """
    Sắp xếp O(n log n) và duyệt gộp khoảng trùng lặp.
    """
    if not khoang:
        return []

    # Sắp xếp theo điểm bắt đầu
    sorted_khoang = sorted(khoang, key=lambda k: k[0])
    ket_qua: list[tuple[int, int]] = [sorted_khoang[0]]

    for dau, cuoi in sorted_khoang[1:]:
        truoc_dau, truoc_cuoi = ket_qua[-1]
        if dau <= truoc_cuoi:
            # Trùng khoảng: Mở rộng điểm kết thúc
            ket_qua[-1] = (truoc_dau, max(truoc_cuoi, cuoi))
        else:
            ket_qua.append((dau, cuoi))

    return ket_qua


# --- BÀI TOÁN 4: TOP K PHẦN TỬ XUẤT HIỆN NHIỀU NHẤT ---
def top_k_phan_tu(danh_sach: list[str], k: int) -> list[tuple[str, int]]:
    """Sử dụng Counter để lấy top k từ khóa xuất hiện nhiều nhất."""
    return Counter(danh_sach).most_common(k)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 09_01: BÀI TẬP THUẬT TOÁN KINH ĐIỂN VỚI PYTHON HIỆN ĐẠI")
    print("=" * 70)

    # 1. Test Two Sum
    print("\n--- 1. BÀI TOÁN TWO SUM ---")
    nums = [2, 7, 11, 15]
    target = 9
    print(f"--- INPUT ---: nums = {nums}, target = {target}")
    vi_tri = two_sum(nums, target)
    print(f"--- OUTPUT ---: Chỉ số hai số cộng lại bằng {target} là: {vi_tri}")

    # 2. Test Ngoặc hợp lệ
    print("\n--- 2. BÀI TOÁN KIỂM TRA DÃY NGOẶC HỢP LỆ ---")
    chuoi_1 = "{[()()]}"
    chuoi_2 = "{[(])}"
    print(f"--- INPUT ---: Chuỗi 1 = '{chuoi_1}' | Chuỗi 2 = '{chuoi_2}'")
    print(f"--- OUTPUT ---:")
    print(f"  * Chuỗi 1 hợp lệ: {kiem_tra_ngoac_hop_le(chuoi_1)}")
    print(f"  * Chuỗi 2 hợp lệ: {kiem_tra_ngoac_hop_le(chuoi_2)}")

    # 3. Test Hợp nhất khoảng
    print("\n--- 3. BÀI TOÁN HỢP NHẤT CÁC KHOẢNG (MERGE INTERVALS) ---")
    cac_khoang = [(1, 3), (2, 6), (8, 10), (15, 18)]
    print(f"--- INPUT ---: {cac_khoang}")
    khoang_sau_gop = hop_nhat_khoang(cac_khoang)
    print(f"--- OUTPUT ---: {khoang_sau_gop}")

    # 4. Test Top K
    print("\n--- 4. BÀI TOÁN TOP K TỪ KHÓA PHỔ BIẾN ---")
    tu_khoa = ["ai", "python", "data", "python", "ai", "cloud", "python", "ai", "ai"]
    print(f"--- INPUT ---: {tu_khoa} (Lấy Top 2)")
    print(f"--- OUTPUT ---: {top_k_phan_tu(tu_khoa, 2)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


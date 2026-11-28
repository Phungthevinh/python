"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 02_Cau_Truc_Du_Lieu_Collections
Bài học: 05_heapq_va_bisect_thuat_toan_du_lieu.py
Tags: #heapq #bisect #priority_queue #binary_search #algorithms #collections
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu và áp dụng heapq: Cây đống Min-Heap, heappush, heappop, heapify O(n).
2. Xây dựng Hàng đợi ưu tiên (Priority Queue) cho hệ thống lập lịch tác vụ.
3. Tìm nhanh Top K phần tử lớn nhất/nhỏ nhất với nlargest/nsmallest.
4. Làm chủ bisect: Tìm kiếm nhị phân O(log n) và chèn giữ nguyên thứ tự với insort.
5. Ứng dụng tra cứu bảng điểm / bậc thang thuế lũy tiến siêu tốc.
"""

import heapq
import bisect
import itertools
from dataclasses import dataclass


# ============================================================================
# PHẦN 1: HEAPQ - HÀNG ĐỢI ƯU TIÊN VÀ MIN-HEAP
# ============================================================================
def demo_heapq_co_ban():
    print("\n--- 1. HEAPQ: CÂY ĐỐNG MIN-HEAP & HEAPIFY ---")
    cac_so = [50, 10, 40, 20, 30]
    print(f"Danh sách gốc ban đầu: {cac_so}")

    # 1. heapify: Biến list thường thành Min-Heap tại chỗ trong O(n)
    heapq.heapify(cac_so)
    print(f"Sau heapify() (đỉnh luôn là số nhỏ nhất {cac_so[0]}): {cac_so}")

    # 2. heappush: Thêm phần tử vào đống O(log n)
    heapq.heappush(cac_so, 5)
    print(f"Sau heappush(5) (đỉnh mới là {cac_so[0]}): {cac_so}")

    # 3. heappop: Rút phần tử nhỏ nhất ra O(log n)
    nho_nhat = heapq.heappop(cac_so)
    print(f"Rút phần tử nhỏ nhất heappop() -> {nho_nhat}, đống còn: {cac_so}")

    # 4. nlargest và nsmallest: Lấy top k phần tử nhanh chóng
    diem_thi = [7.5, 9.0, 6.0, 8.5, 10.0, 5.5, 9.5]
    top_3_cao = heapq.nlargest(3, diem_thi)
    top_2_thap = heapq.nsmallest(2, diem_thi)
    print(f"Top 3 điểm cao nhất: {top_3_cao}")
    print(f"Top 2 điểm thấp nhất: {top_2_thap}")

    # 5. Max-Heap bản địa (Python 3.14 / 3.15+): heapify_max, heappush_max, heappop_max
    max_heap = [10, 50, 20, 40]
    heapq.heapify_max(max_heap)
    heapq.heappush_max(max_heap, 80)
    lon_nhat = heapq.heappop_max(max_heap)
    print(f"Max-Heap bản địa (Python 3.14+): heappop_max() -> {lon_nhat}, đỉnh kế tiếp: {max_heap[0]}")


def demo_priority_queue():
    print("\n--- 2. XÂY DỰNG HÀNG ĐỢI ƯU TIÊN (PRIORITY QUEUE) ---")
    # Tác vụ dạng: (độ_ưu_tiên, nội_dung) - số càng nhỏ ưu tiên càng cao!
    hang_doi_viec = []
    heapq.heappush(hang_doi_viec, (3, "Gửi email chúc mừng sinh nhật"))
    heapq.heappush(hang_doi_viec, (1, "🚨 BÁO ĐỘNG: Máy chủ bị quá tải CPU!"))
    heapq.heappush(hang_doi_viec, (2, "Sao lưu dữ liệu định kỳ"))

    print("Thứ tự xử lý công việc theo độ ưu tiên:")
    while hang_doi_viec:
        uu_tien, cong_viec = heapq.heappop(hang_doi_viec)
        print(f"  [Ưu tiên #{uu_tien}] Thực thi: {cong_viec}")


# ============================================================================
# PHẦN 2: BISECT - TÌM KIẾM NHỊ PHÂN TRÊN DỮ LIỆU ĐÃ SẮP XẾP
# ============================================================================
def demo_bisect():
    print("\n--- 3. BISECT: TÌM KIẾM NHỊ PHÂN VÀ CHÈN O(log n) ---")
    # MẢNG BẮT BUỘC ĐÃ SẮP XẾP TĂNG DẦN
    diem_chuan = [10, 20, 30, 40, 50]
    print(f"Mảng đã sắp xếp: {diem_chuan}")

    # 1. bisect_left / bisect_right: Tìm vị trí chèn lý tưởng
    vi_tri = bisect.bisect_left(diem_chuan, 25)
    print(f"Số 25 nên được chèn vào vị trí index: {vi_tri} (giữa 20 và 30)")

    # 2. insort_left: Chèn phần tử vào mảng và tự động giữ nguyên thứ tự sắp xếp
    bisect.insort_left(diem_chuan, 25)
    print(f"Mảng sau insort_left(25): {diem_chuan}")

    # 3. Ứng dụng quy đổi thang điểm chữ (A, B, C, D, F) siêu tốc
    # Các mốc điểm cắt: [0..50) -> F, [50..65) -> D, [65..80) -> C, [80..90) -> B, [90..100] -> A
    moc_diem = [50, 65, 80, 90]
    hang_chu = ["F", "D", "C", "B", "A"]

    def quy_doi_diem(diem_so: float) -> str:
        # bisect_right tìm đúng nhóm điểm trong O(log n) thay vì 5 câu lệnh if-elif!
        idx = bisect.bisect_right(moc_diem, diem_so)
        return hang_chu[idx]

    bang_test = [45, 52, 75, 88, 98]
    print("\nQuy đổi điểm thi tự động qua bisect:")
    for d in bang_test:
        print(f"  * Điểm {d:>2} ➔ Hạng {quy_doi_diem(d)}")


# ============================================================================
# PHẦN 3: RÀNG BUỘC KIỂU DỮ LIỆU & GIẢI QUYẾT BẤY DỮ LIỆU THỰC TẾ
# ============================================================================
@dataclass(order=True)
class BenhNhanCapCuu:
    muc_do: int         # 1: Nguy kịch nhất, 5: Nhẹ nhất
    ten: str

def demo_kieu_du_lieu_va_tie_breaker():
    print("\n--- 4. QUY ĐỊNH KIỂU DỮ LIỆU & KỸ THUẬT TIE-BREAKER ---")
    
    # Kỹ thuật 1: Dataclass có order=True
    phong_cap_cuu = []
    heapq.heappush(phong_cap_cuu, BenhNhanCapCuu(3, "Nguyễn Văn A (Gãy ngón tay)"))
    heapq.heappush(phong_cap_cuu, BenhNhanCapCuu(1, "Trần Thị B (Ngưng tim)"))
    heapq.heappush(phong_cap_cuu, BenhNhanCapCuu(2, "Lê Văn C (Bỏng nặng)"))
    
    ca_dau_tien = heapq.heappop(phong_cap_cuu)
    print(f"Bệnh nhân xử lý đầu tiên: {ca_dau_tien.ten} [Mức độ #{ca_dau_tien.muc_do}]")

    # Kỹ thuật 2: Tránh lỗi TypeError khi 2 tuple cùng độ ưu tiên chứa Object không so sánh được (dict)
    counter = itertools.count()
    hang_doi_an_toan = []
    
    # Tuple: (do_uu_tien, so_thu_tu_tang_dan, task_dict)
    heapq.heappush(hang_doi_an_toan, (1, next(counter), {"task": "Sửa lỗi login"}))
    heapq.heappush(hang_doi_an_toan, (1, next(counter), {"task": "Backup database"}))
    
    print("\nPriority Queue an toàn chống đụng độ kiểu dữ liệu:")
    while hang_doi_an_toan:
        priority, stt, data = heapq.heappop(hang_doi_an_toan)
        print(f"  Thực thi #{stt} (Ưu tiên {priority}): {data['task']}")


def main():
    print("=" * 70)
    print("📘 BÀI 02_05: HEAPQ VÀ BISECT - CẤU TRÚC DỮ LIỆU THUẬT TOÁN")
    print("=" * 70)
    demo_heapq_co_ban()
    demo_priority_queue()
    demo_bisect()
    demo_kieu_du_lieu_va_tie_breaker()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


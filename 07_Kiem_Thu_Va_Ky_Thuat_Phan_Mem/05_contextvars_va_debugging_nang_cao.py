"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 05_contextvars_va_debugging_nang_cao.py
Tags: #contextvars #pdb #breakpoint #traceback #warnings #assert
Cấp độ: Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu contextvars: Quản lý biến ngữ cảnh độc lập theo từng task/luồng (request_id).
2. Nắm vững lệnh debug breakpoint() / pdb không cần IDE đồ họa.
3. Trích xuất vết lỗi bằng thư viện traceback để ghi log chuyên nghiệp.
4. Quản lý cảnh báo phát hành thư viện bằng module warnings.
5. Hiểu đúng bản chất của câu lệnh assert và cạm bẫy cờ tối ưu -O.
"""

import asyncio
import contextvars
import traceback
import warnings


# ============================================================================
# 1. CONTEXTVARS: BIẾN NGỮ CẢNH TRONG BẤT ĐỒNG BỘ
# ============================================================================
# Tạo một biến ngữ cảnh lưu mã vết yêu cầu (request_id)
bien_request_id: contextvars.ContextVar[str] = contextvars.ContextVar(
    "request_id", default="HE_THONG_MAC_DINH"
)


async def ghi_nhat_ky(hanh_dong: str):
    # Mỗi tác vụ con tự động đọc đúng request_id của phiên mình
    req_id = bien_request_id.get()
    print(f"  📝 [ReqID: {req_id}] {hanh_dong}")


async def xu_ly_yeu_cau(ma_yeu_cau: str, thoi_gian_cho: float):
    # Gán giá trị ngữ cảnh riêng cho phiên này
    token = bien_request_id.set(ma_yeu_cau)
    await ghi_nhat_ky("Bắt đầu xử lý")
    await asyncio.sleep(thoi_gian_cho)
    await ghi_nhat_ky("Hoàn tất xử lý và trả về phản hồi")
    bien_request_id.reset(token)


def demo_contextvars():
    print("[PHẦN 1: CONTEXTVARS TRONG ASYNCIO]")
    print("--- INPUT ---: Chạy song song 2 request REQ-AAA-01 (0.05s) và REQ-BBB-02 (0.02s)")
    print("--- OUTPUT ---:")

    async def run_all():
        # Chạy song song 2 request khác nhau với asyncio.TaskGroup
        async with asyncio.TaskGroup() as tg:
            tg.create_task(xu_ly_yeu_cau("REQ-AAA-01", 0.05))
            tg.create_task(xu_ly_yeu_cau("REQ-BBB-02", 0.02))

    asyncio.run(run_all())


# ============================================================================
# 2. TRACEBACK: TRÍCH XUẤT VẾT LỖI GHI LOG
# ============================================================================
def ham_cap_3():
    return 10 / 0 # Cố tình chia cho 0


def ham_cap_2():
    return ham_cap_3()


def ham_cap_1():
    return ham_cap_2()


def demo_traceback():
    print("\n[PHẦN 2: ĐỊNH DẠNG VẾT LỖI VỚI TRACEBACK]")
    print("--- INPUT ---: Gọi ham_cap_1() -> ham_cap_2() -> ham_cap_3() (10 / 0)")
    print("--- OUTPUT ---:")
    try:
        ham_cap_1()
    except ZeroDivisionError:
        # Lấy toàn bộ cây gia phả vết lỗi dạng chuỗi string
        vet_loi = traceback.format_exc()
        print("Đã bắt và format lỗi thành công để gửi về server Slack/Sentry:")
        # In 4 dòng cuối của trace để gọn màn hình
        dong_cuoi = "\n".join(vet_loi.strip().splitlines()[-4:])
        print(dong_cuoi)


# ============================================================================
# 3. WARNINGS VÀ CẢNH BÁO TÍNH NĂNG CŨ (DEPRECATION)
# ============================================================================
def ham_tinh_tong_cu(a, b):
    warnings.warn(
        "Hàm 'ham_tinh_tong_cu' sẽ bị xóa bỏ trong phiên bản 2.0! Vui lòng dùng 'tinh_tong_moi'.",
        category=DeprecationWarning,
        stacklevel=2
    )
    return a + b


def demo_warnings():
    print("\n[PHẦN 3: PHÁT CẢNH BÁO VỚI WARNINGS]")
    print("--- INPUT ---: Gọi ham_tinh_tong_cu(5, 7)")
    print("--- OUTPUT ---:")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        kq = ham_tinh_tong_cu(5, 7)
        print(f"  Kết quả: {kq}")
        if w:
            print(f"  Cảnh báo nhận được: {w[-1].message}")


# ============================================================================
# 4. ASSERT VÀ BẪY CỜ TỐI ƯU HÓA PYTHON
# ============================================================================
def rut_tien(so_du: float, so_tien: float) -> float:
    # assert chỉ dùng để kiểm tra logic nội bộ của lập trình viên
    assert so_tien > 0, "Số tiền rút bắt buộc phải lớn hơn 0!"
    assert so_du >= so_tien, "Số dư không đủ để rút tiền!"
    return so_du - so_tien


def demo_assert():
    print("\n[PHẦN 4: SỬ DỤNG ASSERT ĐÚNG CÁCH]")
    print("--- INPUT ---: rut_tien(1_000_000, 200_000) và rut_tien(500_000, -50_000)")
    print("--- OUTPUT ---:")
    so_du_moi = rut_tien(1000000, 200000)
    print(f"  Rút tiền thành công, số dư còn lại: {so_du_moi:,} VND")
    try:
        rut_tien(500000, -50000)
    except AssertionError as e:
        print(f"  Assert đã chặn đứng hành vi sai: {e}")


def main():
    print("=" * 70)
    print("BÀI 05: CONTEXTVARS, TRACEBACK, WARNINGS VÀ DEBUGGING NÂNG CAO")
    print("=" * 70)

    demo_contextvars()
    demo_traceback()
    demo_warnings()
    demo_assert()

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 05 DEBUGGING VÀ CONTEXTVARS!")
    print("=" * 70)


if __name__ == "__main__":
    main()


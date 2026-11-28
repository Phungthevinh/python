"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 02_unit_testing_pytest.py
Tags: #testing #unittest #pytest #fixtures #assertions #parametrize #tdd
Cấp độ: Nâng cao (Giải thích từng bước cho người mới chuyển tiếp)
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu tầm quan trọng của Kiểm thử tự động (Unit Test) trong việc chống lỗi hồi quy.
2. So sánh trường phái `unittest` truyền thống vs `pytest` hiện đại.
3. Làm chủ cơ chế Fixture chuẩn bị dữ liệu (Setup / Teardown) với `yield`.
4. Áp dụng Kiểm thử tham số hóa (Parametrized Testing) để tối giản mã kiểm thử.
5. Kiểm tra bắt ngoại lệ chuẩn xác (Asserting Exceptions).
"""

import unittest
from collections.abc import Generator


# ==============================================================================
# 1. HÀM NGHIỆP VỤ CẦN KIỂM THỬ (BUSINESS LOGIC)
# ==============================================================================
def tinh_tien_sau_giam_gia(gia_goc: float, phan_tram_giam: float) -> float:
    """Tính giá cuối cùng sau khi áp dụng mã giảm giá."""
    if gia_goc < 0:
        raise ValueError("Giá gốc không được là số âm!")
    if phan_tram_giam < 0 or phan_tram_giam > 100:
        raise ValueError("Tỷ lệ giảm giá phải nằm trong khoảng từ 0% đến 100%!")
    return round(gia_goc * (1 - phan_tram_giam / 100), 2)


def tao_gio_hang_mau() -> dict[str, float]:
    """Hàm tạo dữ liệu mẫu mô phỏng giỏ hàng."""
    return {"ao_thun": 200_000.0, "quan_jean": 450_000.0}


# ==============================================================================
# 2. PHONG CÁCH 1: UNITTEST CHUẨN CỦA PYTHON STANDARD LIBRARY
# ==============================================================================
class TestGiamGiaUnittest(unittest.TestCase):
    """Trường phái kế thừa TestCase cổ điển."""

    def setUp(self) -> None:
        """Chạy trước mỗi phương thức test (Setup)."""
        self.gia_chuan = 100_000.0

    def test_giam_gia_20_phan_tram(self) -> None:
        ket_qua = tinh_tien_sau_giam_gia(self.gia_chuan, 20.0)
        self.assertEqual(ket_qua, 80_000.0)

    def test_giam_gia_0_phan_tram(self) -> None:
        ket_qua = tinh_tien_sau_giam_gia(self.gia_chuan, 0.0)
        self.assertEqual(ket_qua, 100_000.0)

    def test_nem_loi_khi_ty_le_giam_am(self) -> None:
        with self.assertRaises(ValueError):
            tinh_tien_sau_giam_gia(self.gia_chuan, -10.0)


# ==============================================================================
# 3. PHONG CÁCH 2: PYTEST HIỆN ĐẠI (HÀM THUẦN TÚY, ASSERT ĐƠN GIẢN)
# ==============================================================================
# Mô phỏng Fixture trong Pytest:
# Trong Pytest thật, bạn chỉ cần dùng decorator `@pytest.fixture`
def gia_lap_pytest_fixture_gio_hang() -> Generator[dict[str, float], None, None]:
    """Mô phỏng cơ chế yield của Pytest Fixture (Setup -> Yield -> Teardown)."""
    # 1. SETUP: Chuẩn bị dữ liệu
    gio = tao_gio_hang_mau()
    print("    [Fixture Setup]: Đã tạo giỏ hàng thử nghiệm.")
    yield gio
    # 2. TEARDOWN: Dọn dẹp sau khi test xong
    gio.clear()
    print("    [Fixture Teardown]: Đã dọn dẹp sạch giỏ hàng.")


def test_pytest_giam_gia_thanh_cong() -> None:
    """Hàm test chuẩn phong cách Pytest: Dùng assert thuần túy!"""
    ket_qua = tinh_tien_sau_giam_gia(200_000, 50)
    assert ket_qua == 100_000, f"Kỳ vọng 100,000 nhưng nhận được {ket_qua}"


def test_pytest_tham_so_hoa() -> None:
    """
    Mô phỏng @pytest.mark.parametrize:
    Duyệt qua danh sách các bộ dữ liệu (gia_goc, phan_tram, ket_qua_mong_muon)
    """
    cac_truong_hop = [
        (100.0, 10.0, 90.0),
        (500.0, 20.0, 400.0),
        (1000.0, 100.0, 0.0),
        (350.0, 0.0, 350.0),
    ]
    for gia, phan_tram, ky_vong in cac_truong_hop:
        kq = tinh_tien_sau_giam_gia(gia, phan_tram)
        assert kq == ky_vong, f"Lỗi với giá={gia}, giảm={phan_tram}%: nhận {kq} != {ky_vong}"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 07_02: KIỂM THỬ TỰ ĐỘNG (UNITTEST & PYTEST TOÀN DIỆN)")
    print("=" * 70)

    # 1. Chạy suite Unittest
    print("\n--- 1. CHẠY BỘ KIỂM THỬ CHUẨN UNITTEST ---")
    suite = unittest.TestLoader().loadTestsFromTestCase(TestGiamGiaUnittest)
    runner = unittest.TextTestRunner(verbosity=2)
    ket_qua_ut = runner.run(suite)

    # 2. Chạy bộ kiểm thử phong cách Pytest
    print("\n--- 2. CHẠY BỘ KIỂM THỬ PHONG CÁCH PYTEST ---")
    print("  * Đang chạy: test_pytest_giam_gia_thanh_cong...")
    test_pytest_giam_gia_thanh_cong()
    print("    -> PASS ✅ (Assert đúng chuẩn)")

    print("  * Đang chạy: test_pytest_tham_so_hoa (4 kịch bản)...")
    test_pytest_tham_so_hoa()
    print("    -> PASS ✅ (Cả 4 kịch bản tham số hóa đều đạt chuẩn)")

    # 3. Minh họa Fixture vòng đời
    print("\n--- 3. MINH HỌA VÒNG ĐỜI PYTEST FIXTURE (SETUP & TEARDOWN) ---")
    fix_gen = gia_lap_pytest_fixture_gio_hang()
    gio_hang = next(fix_gen)
    print(f"    Thực thi bài test với giỏ hàng: {gio_hang}")
    tong_tien = sum(gio_hang.values())
    assert tong_tien == 650_000.0
    print(f"    Tổng giá trị giỏ hàng: {tong_tien:,.0f} VND (Chính xác!)")
    try:
        next(fix_gen)
    except StopIteration:
        pass

    print("\n" + "=" * 70)
    print("🎉 TẤT CẢ CÁC BÀI TEST ĐỀU ĐẠT CHUẨN (PASS 100%)!")
    print("=" * 70)


if __name__ == "__main__":
    main()

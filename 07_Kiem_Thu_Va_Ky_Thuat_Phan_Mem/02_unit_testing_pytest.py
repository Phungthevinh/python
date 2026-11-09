"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem
Bài học: 02_unit_testing_pytest.py
Tags: #testing #unittest #pytest #tdd #assertions #test_runner
Cấp độ: Trung cấp đến Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu phương pháp luận Kiểm thử tự động (Unit Testing) và TDD (Test-Driven Development).
2. Viết bộ kiểm thử với thư viện chuẩn `unittest.TestCase`.
3. Kiểm tra các trường hợp biên (Boundary values) và ngoại lệ dự kiến (`assertRaises`).
4. Thiết kế mã nguồn có khả năng kiểm thử cao (High Testability).
"""

import unittest


# --- HÀM NGHIỆP VỤ CẦN ĐƯỢC KIỂM THỬ ---
def kiem_tra_email_hop_le(email: str) -> bool:
    """Kiểm tra cú pháp email cơ bản."""
    if not isinstance(email, str):
        raise TypeError("Email phải là một chuỗi ký tự (str)!")
    email = email.strip()
    return "@" in email and "." in email.split("@")[-1] and not email.startswith("@")


def tinh_giam_gia(gia_goc: float, phan_tram_giam: float) -> float:
    """Tính giá sau giảm giá."""
    if gia_goc < 0 or phan_tram_giam < 0 or phan_tram_giam > 100:
        raise ValueError("Dữ liệu giá hoặc tỷ lệ giảm không hợp lệ!")
    return round(gia_goc * (1 - phan_tram_giam / 100), 2)


# --- BỘ KIỂM THỬ TỰ ĐỘNG (UNIT TEST SUITE) ---
class TestNghiepVuKiemThu(unittest.TestCase):
    def test_email_hop_le(self):
        """Kiểm thử các định dạng email đúng tiêu chuẩn."""
        self.assertTrue(kiem_tra_email_hop_le("user@example.com"))
        self.assertTrue(kiem_tra_email_hop_le("hocvien.python@domain.vn"))

    def test_email_khong_hop_le(self):
        """Kiểm thử các định dạng email sai tiêu chuẩn."""
        self.assertFalse(kiem_tra_email_hop_le("chuoi_khong_co_a_cong.com"))
        self.assertFalse(kiem_tra_email_hop_le("@domain_thieu_username.com"))
        self.assertFalse(kiem_tra_email_hop_le("user@domain_khong_co_dau_cham"))

    def test_email_sai_kieu_du_lieu(self):
        """Kiểm thử việc hàm phải ném ra TypeError khi truyền sai kiểu dữ liệu."""
        with self.assertRaises(TypeError):
            kiem_tra_email_hop_le(12345)  # type: ignore

    def test_tinh_giam_gia_chinh_xac(self):
        """Kiểm thử tính toán giảm giá."""
        self.assertEqual(tinh_giam_gia(100.0, 20.0), 80.0)
        self.assertEqual(tinh_giam_gia(250.0, 0.0), 250.0)
        self.assertEqual(tinh_giam_gia(500.0, 100.0), 0.0)

    def test_tinh_giam_gia_ngoai_le(self):
        """Kiểm thử việc ném ra ValueError khi phần trăm vượt quá 100% hoặc âm."""
        with self.assertRaises(ValueError):
            tinh_giam_gia(100.0, 150.0)
        with self.assertRaises(ValueError):
            tinh_giam_gia(-50.0, 10.0)


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 07_02: KIỂM THỬ TỰ ĐỘNG VỚI UNITTEST VÀ PYTEST")
    print("=" * 70)
    print("--- INPUT ---: Thực thi bộ 5 ca kiểm thử tự động (Unit Test Cases)")
    print("--- OUTPUT ---:\n")

    # Khởi chạy bộ kiểm thử trực tiếp
    suite = unittest.TestLoader().loadTestsFromTestCase(TestNghiepVuKiemThu)
    runner = unittest.TextTestRunner(verbosity=2)
    ket_qua = runner.run(suite)

    print("\n" + "=" * 70)
    if ket_qua.wasSuccessful():
        print(f"✅ TẤT CẢ {ket_qua.testsRun} BÀI TEST ĐÃ PASS THÀNH CÔNG RỰC RỠ!")
    else:
        print(f"❌ CÓ LỖI: {len(ket_qua.failures)} test thất bại, {len(ket_qua.errors)} lỗi cú pháp.")
    print("=" * 70)


if __name__ == "__main__":
    main()


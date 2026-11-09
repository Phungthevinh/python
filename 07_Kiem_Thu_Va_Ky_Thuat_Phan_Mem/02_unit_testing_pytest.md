# 📘 BÀI 02: KIỂM THỬ TỰ ĐỘNG (UNIT TESTING & PYTEST)

---

## 💡 1. Kiểm Thử Tự Động (Unit Test) Là Gì?

Hãy tưởng tượng một nhà máy sản xuất điện thoại thông minh:
- Trước khi đóng hộp bán ra thị trường, từng linh kiện nhỏ nhất (màn hình, camera, loa, cục pin) đều phải qua **băng chuyền kiểm tra chất lượng tự động (KCS / QC)**.
- Trong phần mềm: **Unit Test (Kiểm thử đơn vị)** là những đoạn code nhỏ do chính bạn viết ra nhằm **tự động kiểm tra xem từng hàm của bạn có hoạt động đúng như mong đợi hay không**.
- Nhờ Unit Test, mỗi khi bạn sửa code, bạn chỉ cần bấm 1 phím là toàn bộ 100 bài kiểm tra sẽ chạy trong 1 giây để bảo đảm bạn **không vô tình làm hỏng các tính năng cũ** (Chống lỗi hồi quy - Regression bug)!

---

## 🧪 2. Các Lệnh Khẳng Định (Assertions) Cơ Bản

Trong `unittest`, bạn dùng các câu lệnh khẳng định để đối chiếu kết quả:
- **`self.assertEqual(a, b)`**: Khẳng định giá trị `a` phải bằng giá trị `b`.
- **`self.assertTrue(x)`**: Khẳng định điều kiện `x` phải là `True`.
- **`self.assertFalse(x)`**: Khẳng định điều kiện `x` phải là `False`.
- **`self.assertRaises(LoạiLỗi)`**: Khẳng định khi đưa dữ liệu sai, hàm **bắt buộc phải ném ra lỗi tương ứng**.

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_unit_testing_pytest.py
import unittest

# 1. HÀM CẦN ĐƯỢC KIỂM THỬ
def tinh_tien_sau_giam_gia(gia_goc: float, phan_tram_giam: float) -> float:
    if gia_goc < 0 or phan_tram_giam < 0 or phan_tram_giam > 100:
        raise ValueError("Thông số giá hoặc tỷ lệ giảm không hợp lệ!")
    return gia_goc * (1 - phan_tram_giam / 100)


# 2. BỘ KIỂM THỬ TỰ ĐỘNG
class TestGiamGia(unittest.TestCase):
    def test_giam_gia_20_phan_tram(self):
        """100k giảm 20% phải ra đúng 80k"""
        self.assertEqual(tinh_tien_sau_giam_gia(100.0, 20.0), 80.0)

    def test_khong_giam_gia(self):
        """Giảm 0% thì giá giữ nguyên"""
        self.assertEqual(tinh_tien_sau_giam_gia(200.0, 0.0), 200.0)

    def test_bao_loi_khi_giam_qua_100_phan_tram(self):
        """Giảm 150% phải báo lỗi ValueError"""
        with self.assertRaises(ValueError):
            tinh_tien_sau_giam_gia(100.0, 150.0)


# --- INPUT ---
print("--- INPUT ---: Bắt đầu chạy bộ kiểm thử tự động:")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
suite = unittest.TestLoader().loadTestsFromTestCase(TestGiamGia)
runner = unittest.TextTestRunner(verbosity=2)
ket_qua = runner.run(suite)

if ket_qua.wasSuccessful():
    print("\n🎉 CHÚC MỪNG: Tất cả các bài kiểm thử đều đạt chuẩn (PASS 100%)!")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Bắt đầu chạy bộ kiểm thử tự động:

--- OUTPUT ---:
test_bao_loi_khi_giam_qua_100_phan_tram (__main__.TestGiamGia) ... ok
test_giam_gia_20_phan_tram (__main__.TestGiamGia) ... ok
test_khong_giam_gia (__main__.TestGiamGia) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.001s

OK

🎉 CHÚC MỪNG: Tất cả các bài kiểm thử đều đạt chuẩn (PASS 100%)!
```


# 📘 BÀI 02: KIỂM THỬ TỰ ĐỘNG (UNITTEST & PYTEST TOÀN DIỆN)

---

## 🎯 Góc Nhìn Người Học: Dây Chuyền KCS & Chiếc Phanh Khẩn Cấp

Hãy tưởng tượng bạn đang sản xuất những chiếc xe hơi cao cấp:
- Nếu mỗi lần kỹ sư thay đổi một con ốc ở động cơ, chiếc xe phải được đem chạy thử 500 km ngoài đường cao tốc để xem có nổ lốp không (thử nghiệm thủ công bằng tay), công ty bạn sẽ phá sản vì quá tốn kém và nguy hiểm!
- **Kiểm thử tự động (Unit Test)**: Giống như một **dàn cánh tay robot KCS (Kiểm tra chất lượng)** đứng ngay tại xưởng: Chỉ trong đúng 0.5 giây, robot sẽ tự động nhấn ga, bóp phanh, bật đèn xe 100 lần. Nếu mọi thứ xanh đèn, bạn yên tâm đẩy code lên cho hàng triệu khách hàng sử dụng!
- **Chống lỗi hồi quy (Regression Bugs)**: Bạn sửa tính năng giảm giá cho khách VIP hôm nay, nhưng vô tình làm gãy tính năng thanh toán của khách thường. Nhờ Unit Test, lỗi sẽ bị bắt đứng lại ngay trên máy tính của bạn!

---

## 1. So Sánh Hai Trường Phái: `unittest` vs `pytest`

| Tiêu chí | `unittest` (Thư viện chuẩn) | `pytest` (Tiêu chuẩn công nghiệp số 1) |
| :--- | :--- | :--- |
| **Nguồn gốc** | Có sẵn trong Python (mô phỏng JUnit của Java) | Thư viện bên ngoài cài qua `pip/uv install pytest` |
| **Cú pháp viết** | Bắt buộc phải viết `class` kế thừa `unittest.TestCase` | **Chỉ cần viết hàm thông thường**: `def test_...():` |
| **Câu lệnh kiểm tra** | Rườm rà: `self.assertEqual(a, b)`, `self.assertTrue()` | **Tự nhiên & ngắn gọn**: `assert a == b` |
| **Soi lỗi thất bại (Diff)** | Cơ bản | **Cực kỳ trực quan**: Chỉ rõ từng ký tự/phần tử khác nhau |
| **Tái sử dụng dữ liệu** | `setUp()` và `tearDown()` cứng nhắc | **`@pytest.fixture`** cực kỳ linh hoạt và mạnh mẽ |
| **Kiểm thử nhiều bộ data** | Viết vòng for hoặc dùng thư viện ngoài | **`@pytest.mark.parametrize`** tích hợp sẵn siêu mượt |

---

## 2. Bắt Đầu Viết Pytest Cực Đơn Giản

Trong Pytest, bạn không cần kế thừa bất kỳ class nào:

```python
# test_ung_dung.py
def tinh_tong(a, b):
    return a + b

def test_tinh_tong_so_duong():
    assert tinh_tong(2, 3) == 5

def test_tinh_tong_so_am():
    assert tinh_tong(-1, -1) == -2
```

Chỉ cần gõ lệnh `pytest` ở dòng lệnh, Pytest sẽ tự động tìm tất cả các file có tiền tố `test_*.py` và chạy toàn bộ các hàm bắt đầu bằng `test_*()`!

---

## 3. Khái Niệm Thần Thánh: Pytest Fixtures (`@pytest.fixture`)

### Fixture là gì?
Fixture là cơ chế giúp bạn chuẩn bị dữ liệu hoặc trạng thái môi trường trước khi chạy test (**Setup**), và dọn dẹp sạch sẽ sau khi test xong (**Teardown**).

### Minh họa vòng đời với từ khóa `yield`:
```mermaid
flowchart TD
    A["1. Bắt đầu bài Test"] --> B["2. Chạy khối trước 'yield' của Fixture: Tạo User trong DB"]
    B --> C["3. Thực thi Hàm test_mua_hang(user)"]
    C --> D["4. Hàm test xong, quay lại chạy khối sau 'yield'"]
    D --> E["5. Xóa sạch User khỏi DB: Teardown hoàn tất!"]
```

```python
import pytest

@pytest.fixture
def ket_noi_database():
    # PHẦN 1 (TRƯỚC YIELD): SETUP
    db = khoi_tao_database_tam()
    print("\n[Setup]: Đã kết nối DB tạm thời")

    yield db # Chuyển quyền cho bài test sử dụng

    # PHẦN 2 (SAU YIELD): TEARDOWN
    db.dong_ket_noi()
    print("\n[Teardown]: Đã xóa sạch DB tạm thời!")

# Bài test chỉ cần truyền tên fixture vào tham số:
def test_truy_van(ket_noi_database):
    ket_qua = ket_noi_database.tim_kiem("nguyen_van_a")
    assert ket_qua is not None
```

---

## 4. Kiểm Thử Hàng Loạt Với `@pytest.mark.parametrize`

Thay vì viết 5 hàm test lặp đi lặp lại chỉ khác mỗi tham số:

```python
import pytest

@pytest.mark.parametrize("gia_goc, phan_tram, ky_vong", [
    (100_000, 20, 80_000),
    (200_000, 50, 100_000),
    (500_000, 0,  500_000),
    (100_000, 100, 0),
])
def test_tinh_giam_gia(gia_goc, phan_tram, ky_vong):
    assert tinh_tien_sau_giam_gia(gia_goc, phan_tram) == ky_vong
```

---

## 5. Bắt Lỗi Ngoại Lệ Với `pytest.raises`

Để kiểm tra xem hàm của bạn có ném ra đúng lỗi mong muốn khi người dùng truyền dữ liệu bậy:

```python
import pytest

def test_nem_loi_khi_gia_am():
    with pytest.raises(ValueError, match="không được là số âm"):
        tinh_tien_sau_giam_gia(-500, 10)
```

---

## 6. Các Cờ Lệnh Thông Dụng Khi Chạy Pytest

```bash
# 1. Chạy tất cả các test trong dự án (hoặc qua uv trong dự án hiện đại):
pytest
uv run pytest

# 2. Chạy chi tiết kèm tên từng bài test (Verbose):
pytest -v

# 3. Cho phép in câu lệnh print ra màn hình trong lúc test:
pytest -s

# 4. Chỉ chạy các test có tên chứa từ khóa 'giam_gia':
pytest -k "giam_gia"

# 5. Dừng ngay lập tức khi gặp bài test đầu tiên bị fail:
pytest -x
```

### Ví dụ INPUT / OUTPUT (từ `02_unit_testing_pytest.py`)
```text
--- INPUT ---: Chạy 3 test unittest + 4 kịch bản parametrize + 1 fixture yield
--- OUTPUT ---:
Ran 3 tests in 0.000s -> OK
  * test_pytest_giam_gia_thanh_cong -> PASS ✅
  * test_pytest_tham_so_hoa (4 kịch bản) -> PASS ✅
  * [Fixture Setup] -> Tổng giá trị giỏ hàng: 650,000 VND -> [Fixture Teardown]
```

---

## 7. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Quên tiền tố `test_` ở tên file hoặc tên hàm
Pytest chỉ tự động thu thập file `test_*.py` / `*_test.py` và hàm `def test_*():`. Nếu đặt tên `check_login()`, Pytest sẽ lặng lẽ bỏ qua mà không báo lỗi!

### ⚠️ Bẫy 2: Làm bẩn dữ liệu dùng chung khi dùng `scope="module"` hoặc `scope="session"`
Nếu một fixture trả về đối tượng khả biến (`list`, `dict`) với `scope="module"`, test A sửa dữ liệu đó sẽ làm test B chạy sau bị sai lệch khó hiểu. Mặc định hãy giữ `scope="function"` cho dữ liệu có thể thay đổi.

### ⚠️ Bẫy 3: Phụ thuộc vào thứ tự chạy test
Mỗi bài test phải **độc lập hoàn toàn** (isolated) — không được giả định `test_1` chạy trước `test_2`.

---

## 8. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết test kiểm tra hàm kiểm tra mật khẩu
Viết một hàm `kiem_tra_mat_khau(mk: str) -> bool`: Mật khẩu hợp lệ nếu dài ít nhất 8 ký tự và chứa ít nhất 1 chữ số. Viết bộ test Pytest dùng `@pytest.mark.parametrize` kiểm tra 4 trường hợp (hợp lệ, quá ngắn, không có số, chuỗi rỗng).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import pytest

def kiem_tra_mat_khau(mk: str) -> bool:
    if len(mk) < 8:
        return False
    return any(char.isdigit() for char in mk)

@pytest.mark.parametrize("mat_khau, ket_qua_dung", [
    ("Python2026", True),     # Đạt cả 2 tiêu chí
    ("ngan1", False),         # Quá ngắn (< 8 ký tự)
    ("khongcoso", False),     # Đủ dài nhưng thiếu số
    ("", False),              # Rỗng
])
def test_kiem_tra_mat_khau(mat_khau, ket_qua_dung):
    assert kiem_tra_mat_khau(mat_khau) == ket_qua_dung
```
</details>

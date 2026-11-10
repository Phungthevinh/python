# 🛠️ BÀI 04: BỘ CÔNG CỤ HIỆN ĐẠI NÂNG TẦM DỰ ÁN (UV, RUFF, MYPY & PRE-COMMIT)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình là **một kỹ sư lắp ráp ô tô**. Trước đây, để kiểm tra một chiếc xe, bạn phải dùng một người đo lốp, một người đo động cơ, một người sơn bóng thủ công bằng tay mất hàng giờ đồng hồ (công cụ cũ Flake8, Black, isort chạy bằng Python chậm chạp). Ngày nay, bạn có **một dàn cánh tay robot điều khiển tự động bằng tia laser (viết bằng ngôn ngữ Rust siêu tốc)**: vừa lắp xong linh kiện nào là robot quét sạch bụi bẩn, căn chỉnh ốc vít thẳng hàng tắp chỉ trong 0.01 giây! Bộ ba `uv`, `ruff` và `mypy` chính là những cánh tay robot hiện đại đó!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Chuyển Sang Công Cụ Mới?

Trong giai đoạn 2024-2026+, hệ sinh thái công cụ hỗ trợ lập trình viên Python đã trải qua một cuộc cách mạng vĩ đại:
1. **Từ bỏ sự chậm chạp của `pip` và `virtualenv`**: `uv` (phát triển bởi Astral, viết bằng Rust) ra đời và nhanh hơn pip từ **10 đến 100 lần**. Việc tạo môi trường ảo hoặc cài đặt thư viện nặng chỉ mất vài phần trăm giây.
2. **Gom tất cả các linter về một mối**: Trước đây bạn phải cài `flake8` (bắt lỗi cú pháp), `black` (định dạng thụt lề), `isort` (sắp xếp import), `pyupgrade` (nâng cấp cú pháp cũ). Giờ đây, chỉ cần duy nhất **`ruff`** là thay thế toàn bộ, chạy nhanh gấp 50 lần!
3. **Phát hiện lỗi trước khi chạy với `mypy` / `pyright`**: Tránh lỗi `AttributeError: 'NoneType' object has no attribute 'split'` kinh điển lúc nửa đêm khi khách hàng bấm nút trên web.
4. **Vệ sĩ trước cửa `pre-commit`**: Tự động chặn lại không cho phép `git commit` nếu code chưa được format đẹp hoặc còn lỗi kiểm tra kiểu!

---

## 2. Bảng Tóm Tắt & So Sánh Công Cụ Cũ vs Mới

| Vai trò | Thời kỳ cũ (Chậm & Phân mảnh) | Thời kỳ hiện đại (Nhanh & Tích hợp) | Lợi ích vượt trội |
| :--- | :--- | :--- | :--- |
| **Quản lý Package & Env** | `pip`, `venv`, `poetry`, `pipenv` | **`uv`** (viết bằng Rust) | Tốc độ bàn thờ (sub-millisecond), lưu đệm toàn cầu (global cache) |
| **Linter & Formatter** | `black` + `flake8` + `isort` | **`ruff`** (viết bằng Rust) | Thay thế 4 công cụ, quét hàng triệu dòng code trong 0.2 giây |
| **Kiểm tra kiểu tĩnh** | Không có (chạy mới biết lỗi) | **`mypy`** hoặc **`pyright`** | Phát hiện sai lệch kiểu dữ liệu ngay trong quá trình gõ phím |
| **Tự động hóa Git** | Nhắc nhau bằng miệng | **`pre-commit` hook** | Đảm bảo 100% code đẩy lên GitHub đều sạch bóng không tì vết |

---

## 3. Cấu Hình Chuẩn Trong `pyproject.toml`

Thay vì tạo hàng chục file rác như `.flake8`, `setup.cfg`, `black.toml`, toàn bộ dự án hiện đại được cấu hình trong **một tệp duy nhất: `pyproject.toml`**:

```toml
[project]
name = "du-an-hoc-python"
version = "1.0.0"
requires-python = ">=3.12"

[tool.ruff]
# Độ dài tối đa của một dòng code
line-length = 88
target-version = "py313"

[tool.ruff.lint]
# Kích hoạt các bộ luật kiểm tra:
# E/W: Lỗi chuẩn PEP8
# F: Pyflakes (bắt biến chưa dùng, import thừa)
# I: isort (sắp xếp thư viện theo thứ tự bảng chữ cái)
# UP: pyupgrade (tự động gợi ý cú pháp mới của Python 3.12+)
# B: flake8-bugbear (bắt các bẫy logic nguy hiểm)
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
python_version = "3.13"
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true # Bắt buộc mọi hàm đều phải có type hint
```

---

## 4. Các Lệnh Thực Hành Hàng Ngày Của Lập Trình Viên

### 4.1. Với `uv`:
```bash
# 1. Cài đặt uv (nếu chưa có)
pip install uv

# 2. Tạo môi trường ảo siêu tốc
uv venv

# 3. Kích hoạt môi trường ảo
# Trên Windows:
.venv\Scripts\activate
# Trên Linux/macOS:
source .venv/bin/activate

# 4. Cài thư viện cực nhanh
uv pip install ruff mypy pytest
```

### 4.2. Với `ruff`:
```bash
# Quét toàn bộ dự án để tìm lỗi
ruff check .

# Tự động sửa sạch các lỗi như import thừa, sai thứ tự...
ruff check --fix .

# Tự động thụt lề, căn chỉnh code đẹp mắt chuẩn PEP8
ruff format .
```

### 4.3. Với `mypy`:
```bash
# Soi lỗi kiểu dữ liệu toàn dự án
mypy .
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Dự đoán lỗi mà Mypy sẽ bắt trong đoạn code sau
```python
def tinh_tien_giam(gia_goc: float, ti_le: float) -> float:
    if ti_le < 0:
        return None # Cố tình trả về None
    return gia_goc * (1 - ti_le)

ket_qua = tinh_tien_giam(100000, -0.2)
print(ket_qua.upper())
```
Đoạn code trên có 2 lỗi gì nghiêm trọng mà Mypy và Ruff sẽ bắt được ngay?

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

**Phân tích của Mypy & Ruff:**
1. **Lỗi 1 (Mypy)**: Hàm khai báo kiểu trả về là `-> float`, nhưng nhánh `if ti_le < 0:` lại trả về `return None`. Mypy sẽ báo lỗi:
   `Incompatible return value type (got "None", expected "float")`. Kiểu trả về đúng phải là `float | None`.
2. **Lỗi 2 (Mypy & Runtime)**: `ket_qua` có thể là `None` hoặc `float` (số thực). Nhưng ở dòng cuối bạn lại gọi `.upper()` (phương thức của chuỗi `str`)!
   Khi chạy thực tế chương trình sẽ sập với lỗi: `AttributeError: 'NoneType' object has no attribute 'upper'`. Mypy sẽ cảnh báo lỗi này ngay từ đầu để bạn sửa trước khi đưa lên production!
</details>

---

### 📝 Bài tập 2: Tạo tệp cấu hình `.pre-commit-config.yaml`
Hãy viết nội dung tệp `.pre-commit-config.yaml` chuẩn để trước mỗi lần lập trình viên gõ `git commit`, hệ thống sẽ tự động gọi `ruff` để format code và kiểm tra lỗi.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

**Nội dung `.pre-commit-config.yaml`:**
```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0
    hooks:
      # Chạy linter và tự động sửa lỗi
      - id: ruff
        args: [ --fix ]
      # Chạy formatter chuẩn chỉ
      - id: ruff-format
```

**Cách kích hoạt:**
```bash
pip install pre-commit
pre-commit install
```
Từ nay về sau, mỗi khi bạn gõ `git commit`, Ruff sẽ tự động chạy trước cửa để bảo đảm code sạch bóng!
</details>

---

### 📝 Bài tập 3: Refactor một hàm cũ sang chuẩn Type Hinting hiện đại
Cho hàm sau viết theo phong cách Python 2/3 cũ kỹ không có type hint:
```python
def tim_nguoi(danh_sach, ma_so):
    for u in danh_sach:
        if u["id"] == ma_so:
            return u
    return None
```
Hãy viết lại hàm trên theo phong cách Python 3.12+ chuẩn chỉnh để Mypy ở chế độ `strict` không phàn nàn.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
from typing import Any

# Sử dụng cú pháp union hiện đại | None thay vì Optional
def tim_nguoi(danh_sach: list[dict[str, Any]], ma_so: int) -> dict[str, Any] | None:
    for u in danh_sach:
        if u.get("id") == ma_so:
            return u
    return None
```
</details>


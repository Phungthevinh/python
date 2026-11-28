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

## 2. Bảng Tóm Tắt & So Sánh Công Cụ Cũ vs Mới (Hệ Sinh Thái 2026)

| Vai trò | Thời kỳ cũ (Chậm & Phân mảnh) | Thời kỳ hiện đại (Nhanh & Tích hợp) | Lợi ích vượt trội |
| :--- | :--- | :--- | :--- |
| **Quản lý Package & Env** | `pip`, `venv`, `pyenv`, `poetry`, `pipx` | **`uv`** (Astral, viết bằng Rust) | Thay thế trọn bộ; tự cài Python, tạo `uv.lock`, nhanh gấp 10–100x |
| **Linter & Formatter** | `black` + `flake8` + `isort` + `pyupgrade` | **`ruff`** (Astral, viết bằng Rust) | Thay thế 4+ công cụ, quét hàng triệu dòng code trong 0.2 giây |
| **Kiểm tra kiểu tĩnh** | Không có hoặc chạy chậm | **`ty`** (Astral), **`Pyrefly`** (Meta), **`mypy` / `pyright`** | Thế hệ Rust (`ty`, `Pyrefly`) phản hồi tức thì trong IDE; `mypy` phổ biến cho dự án cũ |
| **Tự động hóa Git** | Nhắc nhau bằng miệng | **`pre-commit` hook** | Đảm bảo 100% code đẩy lên GitHub đều sạch bóng không tì vết |

---

## 3. Cấu Hình Chuẩn Trong `pyproject.toml` (PEP 735)

Thay vì tạo hàng chục file rác như `.flake8`, `setup.cfg`, `black.toml`, toàn bộ dự án hiện đại được cấu hình trong **một tệp duy nhất: `pyproject.toml`**:

```toml
[project]
name = "du-an-hoc-python"
version = "1.0.0"
requires-python = ">=3.13"

[dependency-groups]
dev = [
    "pytest>=8.3.0",
    "ruff>=0.9.0",
    "ty",       # Hoặc "pyrefly" / "mypy>=1.14.0"
]

[tool.ruff]
# Độ dài tối đa của một dòng code
line-length = 88
target-version = "py315"

[tool.ruff.lint]
# E/W: PEP8 | F: Pyflakes | I: isort | UP: pyupgrade | B: flake8-bugbear
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
python_version = "3.15"
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
```

---

## 4. Các Lệnh Thực Hành Hàng Ngày & Ví Dụ INPUT / OUTPUT

### 4.1. Với `uv` (Workflow quản lý dự án chuẩn 2026):
```bash
# 1. Khởi tạo dự án mới & cài đúng phiên bản Python
uv init my-app && cd my-app

# 2. Thêm thư viện chạy chính và thư viện dev (tự ghi vào [dependency-groups])
uv add fastapi pydantic
uv add --dev ruff pytest ty

# 3. Đồng bộ môi trường từ uv.lock (khi clone repo về)
uv sync

# 4. Chạy script / pytest trực tiếp mà không cần activate thủ công
uv run python main.py
uv run pytest
```

### 4.2. Với `ruff` (Lint & Format):
```bash
uv run ruff check .         # Quét lỗi toàn dự án
uv run ruff check --fix .   # Tự động sửa các lỗi có thể sửa được
uv run ruff format .        # Định dạng toàn bộ code chuẩn PEP 8
```

### 4.3. Với Type Checker (`ty`, `Pyrefly`, hoặc `mypy`):
```bash
uv run ty check             # Type checker viết bằng Rust của Astral (siêu tốc)
uv run pyrefly check        # Type checker viết bằng Rust của Meta
uv run mypy .               # Type checker truyền thống chuẩn ổn định
```

### Ví dụ INPUT / OUTPUT (từ `04_cong_cu_ruff_mypy_uv_pre_commit.py`)
```text
--- INPUT ---: Quét các công cụ hiện đại có sẵn trong PATH (uv, ruff, ty, pyrefly, mypy, git)
--- OUTPUT ---:
  - Công cụ uv        : ⚪ Chưa cài (hoặc 🟢 ĐÃ CÀI ĐẶT kèm đường dẫn)
  - Công cụ git       : 🟢 ĐÃ CÀI ĐẶT (C:\Program Files\Git\cmd\git.EXE)
```

---

## 5. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Dùng hook `id: ruff` đã bị khai tử trong `.pre-commit-config.yaml`
Ở các phiên bản mới của `ruff-pre-commit`, hook `id: ruff` đã bị thay thế bằng **`id: ruff-check`** (đi cùng `id: ruff-format`). Dùng tên cũ sẽ phát sinh cảnh báo hoặc lỗi khi chạy `pre-commit`.

### ⚠️ Bẫy 2: Quên commit file `uv.lock` lên Git
Với dự án ứng dụng (App/API), **bắt buộc commit `uv.lock`** để mọi thành viên và server CI/CD cài đúng 100% cùng phiên bản thư viện con.

### ⚠️ Bẫy 3: Chạy `ruff format` và `ruff check --fix` sai thứ tự
Hãy chạy **`ruff check --fix`** trước rồi mới chạy **`ruff format`**, để bước format định dạng lại gọn gàng các đoạn code vừa được auto-fix.

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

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
    rev: v0.11.0
    hooks:
      # Chạy linter và tự động sửa lỗi (hook chuẩn: ruff-check)
      - id: ruff-check
        args: [--fix]
      # Chạy formatter chuẩn chỉ
      - id: ruff-format
```

**Cách kích hoạt:**
```bash
uv tool install pre-commit   # Hoặc: pip install pre-commit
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


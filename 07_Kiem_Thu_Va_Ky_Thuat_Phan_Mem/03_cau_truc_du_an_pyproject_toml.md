# 📦 BÀI 03: TIÊU CHUẨN CẤU TRÚC DỰ ÁN VÀ ĐÓNG GÓI PYPROJECT.TOML

---

## 🎯 Góc Nhìn Người Học: Từ Bàn Làm Việc Bừa Bãi Đến Nhà Máy Đóng Gói

Khi mới bắt đầu học lập trình, bạn thường để tất cả các file `.py`, file `.txt`, file ảnh lộn xộn trong cùng một thư mục (Flat layout).  
Nhưng khi bàn giao dự án cho công ty hoặc muốn phát hành thư viện lên PyPI (Python Package Index) cho toàn thế giới dùng chung:
- **`src/` Layout**: Giống như **khu vực sản xuất phòng sạch vô trùng** - tách biệt hoàn toàn mã nguồn khỏi các bài test, tài liệu và môi trường ảo.
- **`pyproject.toml` (PEP 517 / 518 / 621)**: Giống như **tấm Căn cước công dân và bản hướng dẫn lắp ráp duy nhất** của toàn bộ dự án: khai báo tên, phiên bản, các thư viện phụ thuộc, và cấu hình cho tất cả các công cụ (Ruff, Mypy, Pytest) trong đúng 1 file duy nhất!

---

## 1. Xu Hướng Hiện Đại: Loại Bỏ `setup.py`, Chuẩn Hóa `pyproject.toml`

Trước đây, một dự án Python bị phân mảnh bởi hàng chục file cấu hình rải rác:
- `setup.py` / `setup.cfg` (cho việc build)
- `requirements.txt` (danh sách thư viện)
- `.flake8`, `mypy.ini`, `pytest.ini`, `.black.toml`

Ngày nay, theo chuẩn **PEP 621**, tất cả đều được quy tụ về **một trung tâm duy nhất: `pyproject.toml`**!

---

## 2. Cấu Trúc Thư Mục Chuẩn Công Nghiệp (`src/` Layout)

```text
my_awesome_project/
├── .venv/                      # Môi trường ảo Python độc lập
├── src/                        # Thư mục mã nguồn cốt lõi (src layout)
│   └── my_package/
│       ├── __init__.py         # Khai báo package và public API
│       ├── core.py             # Logic chính
│       └── utils.py            # Tiện ích bổ trợ
├── tests/                      # Thư mục kiểm thử tự động
│   ├── __init__.py
│   └── test_core.py            # Các bài test Pytest
├── docs/                       # Tài liệu hướng dẫn sử dụng
├── .gitignore                  # Bỏ qua git (.venv, __pycache__, .env)
├── README.md                   # Giới thiệu dự án (Markdown)
└── pyproject.toml              # File cấu hình trung tâm duy nhất
```

### Tại sao bắt buộc nên dùng `src/` layout thay vì Flat layout?
| Tiêu chí | Flat Layout (`my_package/` nằm ở thư mục gốc) | `src/` Layout (`src/my_package/`) |
| :--- | :--- | :--- |
| **Import khi test** | Python dễ import nhầm code thô cục bộ chưa qua build | Buộc các bài test phải chạy trên package đã được cài đặt |
| **Trùng tên thư viện** | Rất dễ vô tình làm đè module chuẩn của Python | Cách ly hoàn toàn, an toàn tuyệt đối |
| **Chuẩn đóng gói** | Lỗi thời cho các thư viện lớn | **Chuẩn mực 100% của cộng đồng Python hiện đại** |

---

## 3. Mẫu Cấu Hình `pyproject.toml` Đầy Đủ & Hiện Đại (Chuẩn PEP 621 & PEP 735)

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "my_awesome_project"
version = "0.1.0"
description = "Dự án mẫu chuẩn Python 3.15"
readme = "README.md"
requires-python = ">=3.13"
license = "MIT"
authors = [
    { name = "Lập trình viên Python", email = "dev@example.com" }
]
dependencies = [
    "rich>=13.9.0",
    "pydantic>=2.10.0",
    "httpx>=0.28.0"
]

# Chuẩn PEP 735 (được uv và pip >= 25.1 hỗ trợ chính thức):
# Tách riêng nhóm công cụ phát triển, không bị đóng gói lên PyPI!
[dependency-groups]
dev = [
    "pytest>=8.3.0",
    "ruff>=0.9.0",
    "ty",          # Type checker viết bằng Rust của Astral (hoặc mypy / pyrefly)
]

# Cấu hình Linter & Formatter siêu tốc RUFF
[tool.ruff]
line-length = 88
target-version = "py315"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

# Cấu hình Pytest
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]

# Cấu hình Mypy (nếu dự án dùng mypy)
[tool.mypy]
python_version = "3.15"
strict = true
```

---

## 4. Các Lệnh Thao Tác Dự Án & Đóng Gói Thường Dùng (Workflow 2026)

### 4.1. Khởi tạo & đồng bộ dự án với `uv` (Khuyên dùng):
```bash
# Khởi tạo dự án chuẩn src/ layout + pyproject.toml:
uv init --package my_awesome_project

# Thêm thư viện chạy chính và thư viện phát triển (tự ghi vào [dependency-groups]):
uv add httpx pydantic
uv add --dev pytest ruff ty

# Đồng bộ toàn bộ môi trường ảo & uv.lock chỉ trong < 1 giây:
uv sync

# Chạy test / lệnh bên trong môi trường ảo mà không cần activate thủ công:
uv run pytest
```

### 4.2. Cài đặt chế độ phát triển (Editable Mode) với `pip`:
```bash
# Bằng pip (>= 25.1 hỗ trợ --group dev theo PEP 735):
pip install -e . --group dev
```

### 4.3. Đóng gói ra file Wheel (`.whl`) để phân phối:
```bash
# Cách hiện đại bằng uv:
uv build

# Hoặc dùng công cụ build chuẩn PyPA:
python -m build
```

### Ví dụ INPUT / OUTPUT khi đóng gói
```text
--- INPUT ---: Chạy `uv build` tại thư mục gốc chứa pyproject.toml
--- OUTPUT ---:
Building source distribution...
Building wheel from source distribution...
Successfully built dist/my_awesome_project-0.1.0.tar.gz
Successfully built dist/my_awesome_project-0.1.0-py3-none-any.whl
```

---

## 5. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Quên khai báo `[build-system]`
Nếu trong `pyproject.toml` không có khối `[build-system]`, công cụ `pip` sẽ không biết dùng backend nào (như `hatchling`, `flit_core`, `setuptools`) để biên dịch package, gây lỗi khi cài đặt!

### ⚠️ Bẫy 2: Đặt tên package chứa dấu gạch ngang `-` trong mã Python
Tên dự án trên PyPI có thể là `my-awesome-project`, nhưng tên thư mục code bên trong `src/` bắt buộc phải dùng dấu gạch dưới `my_awesome_project` vì cú pháp Python không cho phép `import my-awesome-project` (dấu `-` bị hiểu nhầm là phép trừ)!

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Khai báo CLI Entry Point trong `pyproject.toml`
Làm thế nào để khi người dùng cài đặt package của bạn, họ có thể gõ ngay câu lệnh `chao-mung` ở màn hình Terminal để chạy hàm `main()` trong file `src/my_package/cli.py`?

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

Thêm khối `[project.scripts]` vào file `pyproject.toml`:

```toml
[project.scripts]
chao-mung = "my_package.cli:main"
```

Sau khi chạy `pip install -e .`, lệnh `chao-mung` sẽ tự động có mặt trên Terminal của hệ điều hành!
</details>

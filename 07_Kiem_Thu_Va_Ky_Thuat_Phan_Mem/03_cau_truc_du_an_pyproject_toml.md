# 📦 BÀI 03: TIÊU CHUẨN CẤU TRÚC DỰ ÁN VÀ ĐÓNG GÓI PYPROJECT.TOML

---

## 1. Xu Hướng Hiện Đại: Loại Bỏ `setup.py`, Chuẩn Hóa `pyproject.toml`
Theo tiêu chuẩn PEP 517, PEP 518 và PEP 621, tệp `pyproject.toml` đã chính thức trở thành trung tâm cấu hình duy nhất cho các dự án Python hiện đại, thay thế cho:
- `setup.py` / `setup.cfg`
- `requirements.txt` (cho package build)
- Các file cấu hình rải rác như `.flake8`, `mypy.ini`, `pytest.ini`.

---

## 2. Cấu Trúc Thư Mục Chuẩn Công Nghiệp (Src-Layout)
```text
my_awesome_project/
├── .venv/                      # Môi trường ảo độc lập
├── src/                        # Thư mục chứa mã nguồn cốt lõi (src layout)
│   └── my_package/
│       ├── __init__.py
│       ├── core.py
│       └── utils.py
├── tests/                      # Thư mục kiểm thử tự động
│   ├── __init__.py
│   └── test_core.py
├── docs/                       # Tài liệu dự án
├── .gitignore                  # Bỏ qua git (venv, pycache, .env)
├── README.md                   # Giới thiệu dự án
└── pyproject.toml              # File cấu hình duy nhất
```

> **Tại sao nên dùng `src/` layout?**  
> Tránh việc import nhầm mã nguồn cục bộ chưa qua đóng gói hoặc cài đặt, đảm bảo các bài test chạy trên chính package đã được build hoàn chỉnh.

---

## 3. Mẫu Cấu Hình `pyproject.toml` Hoàn Chỉnh

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "my_awesome_project"
version = "0.1.0"
description = "Dự án mẫu chuẩn Python 3.15"
readme = "README.md"
requires-python = ">=3.12"
license = { text = "MIT" }
authors = [
    { name = "Lập trình viên Python", email = "dev@example.com" }
]
dependencies = [
    "rich>=13.0.0",
    "pydantic>=2.5.0",
    "httpx>=0.27.0"
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "ruff>=0.5.0",
    "mypy>=1.10.0"
]

# Cấu hình Linter & Formatter siêu tốc RUFF
[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP"]

# Cấu hình Pytest
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
```

---

## 4. Các Công Cụ Quản Lý Mới Nhất
- **`uv` (Astral)**: Trình quản lý package và thông dịch viên viết bằng Rust, tốc độ cài đặt nhanh gấp 10-100 lần so với pip truyền thống.
- **`ruff`**: Thay thế toàn bộ Flake8, Black, Isort, Pylint trong một binary duy nhất.


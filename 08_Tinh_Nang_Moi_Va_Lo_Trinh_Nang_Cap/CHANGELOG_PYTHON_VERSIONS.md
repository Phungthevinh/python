# 📜 BẢN ĐỒ TIẾN HÓA CÁC PHIÊN BẢN PYTHON (3.10 ➔ 3.16 Roadmap)

---

## ⚡ Tổng Quan Lộ Trình Phát Triển (Cập Nhật 11/2026)

| Phiên bản | Thời điểm phát hành | Điểm nhấn kiến trúc cốt lõi | Các PEPs tiêu biểu |
| :---: | :---: | :--- | :--- |
| **Python 3.10** | 10/2021 | Khớp mẫu cấu trúc (`match/case`), Kiểu Union `int \| str`, Định vị dòng lỗi chính xác. | PEP 634/635/636 (Pattern Matching)<br>PEP 604 (`int \| str`)<br>PEP 626 |
| **Python 3.11** | 10/2022 | Faster CPython (tăng tốc 10–60%), `ExceptionGroup`/`except*`, `tomllib`, `asyncio.TaskGroup`. | PEP 654 (Exception Groups)<br>PEP 657 (Tracebacks)<br>PEP 680 (`tomllib`)<br>PEP 678 (`add_note`) |
| **Python 3.12** | 10/2023 | Cú pháp Type Parameter PEP 695, F-String không giới hạn nháy, Per-Interpreter GIL, Báo lỗi thông minh. | PEP 695 (Type Parameter Syntax)<br>PEP 701 (F-strings)<br>PEP 684 (Per-Interpreter GIL) |
| **Python 3.13** | 10/2024 | Free-threaded CPython (thử nghiệm), Nền tảng JIT Tier 2, PyREPL đa dòng mới, `@warnings.deprecated`. | PEP 703 (Optional GIL)<br>PEP 744 (JIT Compiler)<br>PEP 702 (`warnings.deprecated`) |
| **Python 3.14** | 10/2025 | Deferred Annotations & `annotationlib`, Template Strings (`t"..."`), Free-threaded **chính thức được hỗ trợ**, `compression.zstd`, Sub-interpreters stdlib, REPL Syntax Highlighting. | PEP 649/749 (`annotationlib`)<br>PEP 750 (`t-strings`)<br>PEP 779 (Free-threaded Supported)<br>PEP 734, PEP 784 (`zstd`), PEP 758, PEP 765, PEP 768 |
| **Python 3.15** | 10/2026 | Explicit Lazy Imports (`lazy import`), Built-in `frozendict` & `sentinel`, **UTF-8 mặc định toàn cục**, Tachyon Sampling Profiler, Unpacking comprehension, JIT tăng tốc ~7–12%, Free-threaded Stable ABI. | PEP 810 (`lazy import`), PEP 814 (`frozendict`)<br>PEP 661 (`sentinel`), PEP 686 (UTF-8 Default)<br>PEP 799 (`profiling.sampling` Tachyon)<br>PEP 798, PEP 728/747/800, PEP 803/820/793, PEP 831 |
| **Python 3.16** *(Alpha)* | Alpha 10–11/2026<br>Final dự kiến 10/2027 | Regex nâng cao chuẩn UTS #18 (`\p{...}`, set ops), C-accelerated `uuid4()`/`uuid7()` (nhanh 15–30x), SSL ECH (OpenSSL 4.0+), tối ưu khởi động & GC. | PEP 826 (Python 3.16 Release Schedule) |

---

## 🔍 Chi Tiết Thay Đổi & Ví Dụ Minh Họa Qua Từng Phiên Bản

### 1. Python 3.10 (2021): Khớp Mẫu Cấu Trúc (Pattern Matching)
- **PEP 634**: Cú pháp `match...case`:
  ```python
  match lenh.split():
      case ["di", huong]: print(f"Đi về hướng {huong}")
      case ["nhat", vat]: print(f"Nhặt món đồ {vat}")
      case _: print("Lệnh không hợp lệ")
  ```
- **PEP 604**: Cho phép viết kiểu `int | str` thay cho `Union[int, str]`.

---

### 2. Python 3.11 (2022): Tăng Tốc Vượt Bậc & Bắt Nhóm Ngoại Lệ
- **Faster CPython**: Specializing Adaptive Interpreter giúp code tự động nhanh hơn 10%–60% so với 3.10.
- **PEP 654 (`ExceptionGroup` & `except*`)**: Bắt nhiều ngoại lệ đồng thời phát sinh trong `asyncio.TaskGroup`.
- **`tomllib`**: Đọc file `.toml` tích hợp sẵn trong thư viện chuẩn.

---

### 3. Python 3.12 (2023): F-Strings Mạnh Mẽ & Cú Pháp Kiểu Mới
- **PEP 701**: Dùng lại cùng loại dấu nháy lồng nhau, dấu `\` và comment bên trong `{}` của f-string.
- **PEP 695**: Cú pháp `type Alias = ...` và Generic `def f[T](x: T) -> T:` tinh giản.
- **Thông báo lỗi thông minh**: Gợi ý sửa lỗi gõ sai chính tả và nhắc nhở `import` bị thiếu.

---

### 4. Python 3.13 (2024): Bước Đệm Free-Threaded & PyREPL Mới
- **PEP 703**: Ra mắt bản build **Free-threaded (không có GIL)** ở trạng thái thử nghiệm (`python3.13t`).
- **PEP 744**: Đặt nền móng trình dịch động Copy-and-Patch JIT (Tier 2).
- **PyREPL**: REPL dòng lệnh mới hỗ trợ chỉnh sửa đa dòng, F1/F2/F3 paste mode, traceback có màu.
- **PEP 702**: Decorator chuẩn `@warnings.deprecated`.

---

### 5. Python 3.14 (10/2025): An Toàn Chuỗi, Đa Thông Dịch & Free-Threaded Chính Thức
- **PEP 649 / PEP 749 (`annotationlib`)**: Trì hoãn phân giải Type Annotations; truy xuất qua 3 định dạng chính thức: `Format.VALUE`, `Format.FORWARDREF`, **`Format.STRING`**.
- **PEP 750 (`t-strings`)**: Chuỗi mẫu `t"..."` trả về `string.templatelib.Template` giúp chống XSS / SQL Injection tận gốc.
- **PEP 779**: Free-threaded Python chính thức đạt trạng thái **Supported** (Phase II).
- **PEP 734**: `concurrent.interpreters` và `concurrent.futures.InterpreterPoolExecutor`.
- **PEP 784**: Thư viện nén Zstandard tích hợp sẵn `compression.zstd`.
- **PEP 758 & PEP 765 & PEP 768**: `except ValueError, TypeError:` không cần ngoặc tròn; cảnh báo cấm `return`/`break`/`continue` trong `finally`; giao diện debugger ngoài an toàn (`sys.remote_exec`).
- **DX & Stdlib**: **REPL Syntax Highlighting** gốc, CLI màu sắc (`unittest`, `argparse`, `json`, `calendar`), UUID v6/v7/v8, `python -m asyncio ps/pstree`.

---

### 6. Python 3.15 (10/2026): Khởi Động Siêu Nhanh, UTF-8 Mặc Định & Tachyon Profiler
- **PEP 810 (`lazy import`)**: Hoãn nạp module nặng cho đến lần truy cập đầu tiên:
  ```python
  lazy import pandas as pd  # Chỉ thực sự nạp khi code chạm vào `pd`
  ```
- **PEP 814 (`frozendict`)**: Kiểu từ điển bất biến, hashable có sẵn trong `builtins`.
- **PEP 661 (`sentinel`)**: Kiểu tạo giá trị sentinel duy nhất có sẵn trong `builtins`.
- **PEP 686 (UTF-8 Mode mặc định)**: `open()` mặc định dùng UTF-8 trên mọi nền tảng (kể cả Windows).
- **PEP 799 (`profiling.sampling` / Tachyon)**: Bộ sampling profiler tần số cao chi phí cực thấp tích hợp sẵn.
- **PEP 798**: Cho phép unpacking (`*`, `**`) ngay trong list/set/dict comprehension.
- **Typing & Runtime**: PEP 728 (`TypedDict` extra items), PEP 747 (`TypeForm`), PEP 800 (Disjoint bases), JIT cải tiến (~7–12% speedup), Stable ABI cho Free-threaded (PEP 803/820/793), Frame pointers mặc định (PEP 831).

---

### 7. Lộ Trình Python 3.16 (PEP 826 — Đang Ở Giai Đoạn Alpha)
- **Mốc thời gian**: Alpha 1 (13/10/2026), Alpha 2 (10/11/2026), Beta 1 Feature Freeze (04/05/2027), **Final 3.16.0 dự kiến 05/10/2027**.
- **Tính năng sớm nổi bật ở Alpha 1–2**:
  - **Regex nâng cao (UTS #18)**: Hỗ trợ Unicode property escapes (`\p{Lu}`), tập ký tự lồng nhau và phép toán tập hợp (`&&`, `--`, `||`).
  - **C-Accelerated UUIDs**: `uuid4()` và `uuid7()` viết tối ưu bằng C, nhanh hơn khoảng 15x–30x.
  - **Bảo mật & Hiệu năng**: Hỗ trợ Encrypted Client Hello (ECH) trong `ssl` (với OpenSSL 4.0+), tối ưu khởi động và Garbage Collector.

---

## 🛠️ Cẩm Nang Nâng Cấp Dự Án (Migration Checklist 2026)

1. **Từ Python 3.8–3.11 lên 3.14 / 3.15**:
   - Thay `Union[A, B]` / `Optional[A]` ➔ `A | B` / `A | None`; dùng `collections.abc` thay vì `typing.Generator`/`Callable`.
   - Chuyển `setup.py` / `requirements.txt` ➔ `pyproject.toml` với **PEP 735 `[dependency-groups]`**.
   - Chuẩn hóa bộ công cụ Rust: **`uv`** (quản lý dự án/env), **`ruff`** (lint + format, pre-commit hook `ruff-check`), và type checker **`ty` / `Pyrefly`** (hoặc `mypy`).
2. **Tận dụng tối đa Python 3.14 & 3.15**:
   - Dùng `asyncio.TaskGroup()` & `asyncio.timeout()` thay cho `gather()` / `wait_for()`.
   - Bỏ dần `from __future__ import annotations` trên dự án `>=3.14` nhờ PEP 649/749 và `annotationlib` (`Format.VALUE` / `Format.STRING`).
   - Áp dụng `lazy import` (PEP 810) cho công cụ CLI để giảm thời gian khởi động, `compression.zstd` thay cho `gzip` khi cần nén nhanh, và `profiling.sampling` (Tachyon) để đo hiệu năng production.
   - Khi chạy Free-threaded (`python3.14t` / `python3.15t`), luôn giữ `threading.Lock` bảo vệ dữ liệu nghiệp vụ chia sẻ.

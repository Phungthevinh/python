# 📜 BẢN ĐỒ TIẾN HÓA CÁC PHIÊN BẢN PYTHON (3.10 ➔ 3.15+)

---

## ⚡ Tổng Quan Lộ Trình Phát Triển

| Phiên bản | Năm phát hành | Điểm nhấn kiến trúc cốt lõi | Các PEPs tiêu biểu |
| :---: | :---: | :--- | :--- |
| **Python 3.10** | 2021 | Khớp mẫu cấu trúc (Pattern Matching), Kiểu Union với toán tử pipe `\|`, Định vị lỗi chính xác trong traceback. | PEP 634/635/636 (Structural Pattern Matching)<br>PEP 604 (Union operator `int \| str`)<br>PEP 626 (Precise line numbers) |
| **Python 3.11** | 2022 | Dự án Faster CPython (tăng tốc 10-60%), Bắt nhóm ngoại lệ đồng thời (`ExceptionGroup`), Định dạng TOML tích hợp (`tomllib`), `asyncio.TaskGroup`. | PEP 654 (Exception Groups)<br>PEP 657 (Fine-grained Tracebacks)<br>PEP 680 (tomllib)<br>PEP 678 (add_note) |
| **Python 3.12** | 2023 | Cú pháp Type Parameter mới PEP 695, F-String không giới hạn ký tự nháy, GIL riêng biệt cho từng sub-interpreter, Báo lỗi thấu hiểu người dùng. | PEP 695 (Type Parameter Syntax)<br>PEP 701 (Syntactic formalization of f-strings)<br>PEP 684 (Per-Interpreter GIL) |
| **Python 3.13** | 2024 | Free-threaded CPython (Bỏ khóa GIL), Trình dịch động Just-In-Time (JIT) thử nghiệm, REPL tương tác mới, Decorator `@deprecated`. | PEP 703 (Making the GIL Optional)<br>PEP 744 (JIT Compiler Tier 2)<br>PEP 702 (warnings.deprecated) |
| **Python 3.14** | 2025 | Đánh giá hoãn lại các chú thích kiểu (Deferred Evaluation), Module `annotationlib`, Template Strings (`t"..."`), Tối ưu hóa sâu hiệu năng bộ nhớ. | PEP 649 / PEP 749 (Deferred Evaluation of Annotations)<br>PEP 750 (Template Strings / t-strings) |
| **Python 3.15** | 2026 | Hoàn thiện độ ổn định Free-threaded runtime trên máy chủ, JIT tối ưu hóa đa nhân, Cải tiến sâu chuẩn gõ tĩnh. | Hoàn thiện PEP 703, Bộ công cụ profiling & diagnostics nâng cao |

---

## 🔍 Chi Tiết Thay Đổi & Ví Dụ Minh Họa Qua Từng Phiên Bản

### 1. Python 3.10: Khớp Mẫu Cấu Trúc (Pattern Matching)
- **PEP 634**: Cú pháp `match...case` mang sức mạnh của pattern matching trong Rust/Scala vào Python:
  ```python
  match lenh.split():
      case ["di", huong]: print(f"Đi về hướng {huong}")
      case ["nhat", vat]: print(f"Nhặt món đồ {vat}")
      case _: print("Lệnh không hợp lệ")
  ```
- **PEP 604**: Cho phép viết kiểu `int | str` thay cho `Union[int, str]`.

---

### 2. Python 3.11: Tăng Tốc Vượt Bậc & Bắt Nhóm Ngoại Lệ
- **Faster CPython**: Tối ưu hóa bộ thông dịch (Specializing Adaptive Interpreter), code tự động nhanh hơn 10% - 60% so với bản 3.10.
- **PEP 654 (ExceptionGroup)**: Bắt nhiều ngoại lệ đồng thời phát sinh trong các luồng TaskGroup:
  ```python
  try:
      chay_song_song()
  except* ValueError as eg:
      print("Bắt các lỗi ValueError trong nhóm:", eg.exceptions)
  ```
- **`tomllib`**: Đọc file `.toml` tích hợp sẵn trong thư viện chuẩn, không cần cài đặt thư viện ngoài.

---

### 3. Python 3.12: F-Strings Mạnh Mẽ & Cú Pháp Kiểu Mới
- **PEP 701**: Cho phép dùng cùng loại dấu nháy lồng nhau bên trong F-String, dùng ký tự gạch chéo `\` và ghi chú bên trong biểu thức `{}`:
  ```python
  f"Danh sách: {', '.join([f'#{item}' for item in danh_sach])}"
  ```
- **PEP 695**: Cú pháp `type` và Generic `def f[T](x: T)` tinh giản, loại bỏ sự rườm rà của `TypeVar`.
- **Thông báo lỗi thông minh**: Tự động gợi ý sửa lỗi gõ sai chính tả và nhắc nhở import thư viện bị thiếu.

---

### 4. Python 3.13: Kỷ Nguyên Free-Threaded & JIT
- **PEP 703**: Lần đầu tiên trong lịch sử 30 năm, CPython cung cấp chế độ **Free-threaded (không có GIL)**, cho phép đa luồng CPU chạy song song đa nhân thật sự.
- **PEP 744**: Trình dịch động JIT (Tier 2) dịch bytecode nóng sang mã máy của chip xử lý.
- **Enhanced REPL**: Giao diện dòng lệnh có màu sắc, phím F1/F2 xem trợ giúp, paste nhiều dòng không vỡ thụt lề.
- **PEP 702**: Decorator chuẩn `@warnings.deprecated`.

---

### 5. Python 3.14 & Python 3.15: Tối Ưu Hóa Tối Đa
- **PEP 649 / PEP 749**: Trì hoãn phân giải Type Annotations giúp giảm tải bộ nhớ khi khởi động chương trình và nạp module lớn (như PyTorch, Pandas) nhanh hơn đáng kể.
- **Module `annotationlib`**: Cung cấp API chuẩn để truy xuất siêu dữ liệu kiểu theo 3 định dạng (`VALUE`, `FORWARDREF`, `SOURCE`).
- **PEP 750 (Template Strings / `t"..."`)**: Chuỗi mẫu có thể tùy biến xử lý, ngăn ngừa lỗ hổng bảo mật SQL Injection và XSS.

---

## 🛠️ Cẩm Nang Nâng Cấp Dự Án (Migration Checklist)

1. **Từ Python 3.8 / 3.9 lên 3.12+**:
   - Thay thế `Union[A, B]` bằng `A | B`.
   - Thay thế `Optional[A]` bằng `A | None`.
   - Chuyển `setup.py` / `requirements.txt` sang `pyproject.toml`.
   - Chuyển sang công cụ siêu tốc `uv` và `ruff`.
2. **Từ Python 3.11 lên 3.13 / 3.15**:
   - Tận dụng `asyncio.TaskGroup()` thay cho `asyncio.gather()`.
   - Dùng cú pháp `type TenKieu = ...` và Generic PEP 695.
   - Thử nghiệm chạy đa luồng CPU không GIL với cờ `-X gil=0` (đảm bảo code dùng `threading.Lock` cho biến chia sẻ).

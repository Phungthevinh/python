# 📜 BẢN ĐỒ TIẾN HÓA CÁC PHIÊN BẢN PYTHON (3.11 ➔ 3.15+)

---

## ⚡ Tổng Quan Lộ Trình Phát Triển

| Phiên bản | Năm phát hành | Điểm nhấn kiến trúc cốt lõi | Các PEPs tiêu biểu |
| :---: | :---: | :--- | :--- |
| **Python 3.11** | 2022 | Dự án Faster CPython (tăng tốc 10-60%), Bắt nhóm ngoại lệ đồng thời, Định dạng TOML tích hợp. | PEP 654 (Exception Groups)<br>PEP 657 (Fine-grained Tracebacks)<br>PEP 680 (tomllib) |
| **Python 3.12** | 2023 | Cú pháp Type Parameter mới, F-String không giới hạn ký tự nháy, GIL riêng biệt cho từng sub-interpreter. | PEP 695 (Type Parameter Syntax)<br>PEP 701 (Syntactic formalization of f-strings)<br>PEP 684 (Per-Interpreter GIL) |
| **Python 3.13** | 2024 | Free-threaded CPython (Bỏ khóa GIL), Trình dịch động Just-In-Time (JIT) thử nghiệm, REPL tương tác mới. | PEP 703 (Making the GIL Optional)<br>PEP 744 (JIT Compiler Tier 2)<br>PEP 702 (warnings.deprecated) |
| **Python 3.14** | 2025 | Đánh giá hoãn lại các chú thích kiểu, Module `annotationlib`, Tối ưu hóa sâu hiệu năng bộ nhớ. | PEP 649 / PEP 749 (Deferred Evaluation of Annotations)<br>PEP 750 (Template Strings / t-strings) |
| **Python 3.15** | 2026 | Hoàn thiện độ ổn định Free-threaded runtime, JIT tối ưu hóa đa nhân, Cải tiến sâu chuẩn gõ tĩnh. | Hoàn thiện PEP 703, Bộ công cụ profiling & diagnostics nâng cao |

---

## 🔍 Chi Tiết Từng Phiên Bản

### 1. Python 3.12: F-Strings Mạnh Mẽ & Cú Pháp Kiểu Mới
- **PEP 701**: Cho phép dùng cùng loại dấu nháy lồng nhau bên trong F-String, dùng ký tự gạch chéo `\` và ghi chú bên trong biểu thức `{}`:
  ```python
  # Trước 3.12: Lỗi SyntaxError
  # Từ 3.12+: Hợp lệ hoàn toàn
  f"Danh sách: {', '.join(['táo', 'chuối'])}"
  ```
- **PEP 695**: Cú pháp `type` và Generic `def f[T](x: T)` tinh giản, loại bỏ sự rườm rà của `TypeVar`.

### 2. Python 3.13: Kỷ Nguyên Free-Threaded & JIT
- **PEP 703**: Lần đầu tiên trong lịch sử 30 năm, CPython có thể chạy đa luồng CPU mà không bị GIL chặn.
- **Enhanced REPL**: Giao diện dòng lệnh có màu sắc, phím F1/F2 xem trợ giúp, điều hướng đa dòng như một code editor thu nhỏ.

### 3. Python 3.14 & Python 3.15: Tối Ưu Hóa Tối Đa
- **PEP 649 / PEP 749**: Trì hoãn phân giải Type Annotations giúp giảm tải bộ nhớ khi khởi động chương trình và nạp module lớn (như PyTorch, Pandas) nhanh hơn đáng kể.
- **Module `annotationlib`**: Cung cấp API chuẩn để truy xuất siêu dữ liệu kiểu mà không làm phát sinh side-effects.


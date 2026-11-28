# 📘 BÀI 01: CÁC ĐỘT PHÁ CỦA PYTHON 3.12 VÀ PYTHON 3.13 (GIẢI THÍCH DỄ HIỂU)

---

## 🎯 Góc Nhìn Người Học: Cuộc Lột Xác Kỷ Nguyên Mới Của Python

Nếu các phiên bản Python trước 3.12 tập trung vào việc tinh chỉnh nội tại, thì **Python 3.12 và 3.13** đánh dấu hai bước chuyển mình lịch sử:
1. **Python 3.12**: Xóa bỏ những ức chế cú pháp tồn tại hàng chục năm (F-Strings không còn bị cấm dùng chung dấu nháy kép, Generics thanh thoát không cần `TypeVar`, và thông báo lỗi thông minh đến mức tự chỉ ra từ bạn gõ sai chính tả!).
2. **Python 3.13**: Bước vào kỷ nguyên hiệu năng cao thực thụ:
   - Thử nghiệm trình dịch động **JIT (Just-In-Time Compiler)**.
   - Bản dựng **Free-threaded CPython (PEP 703)** chính thức loại bỏ hoàn toàn khóa GIL!
   - Giao diện dòng lệnh **REPL tương tác mới** đẹp mắt và thông minh như một code editor.

---

## 1. Chi Tiết Đột Phá Trên Python 3.12

### 1.1. PEP 701: Giải Phóng Sức Mạnh Của F-Strings
Trước Python 3.12, quy tắc viết f-string rất cứng nhắc:
- Nếu chuỗi bao ngoài dùng nháy kép `f"..."`, thì bên trong `{...}` bạn tuyệt đối không được dùng lại nháy kép.
- Không được dùng dấu gạch chéo ngược `\` hoặc ghi chú comment bên trong `{}`.

**Từ Python 3.12 trở đi:** Mọi giới hạn bị xóa bỏ hoàn toàn!
```python
danh_sach = ["cam", "táo", "xoài"]

# Hợp lệ 100% trên Python 3.12+: Dùng lại nháy kép lồng nhau thoải mái!
thong_bao = f"Trái cây: {", ".join([f"#{item.upper()}" for item in danh_sach])}"
```

### 1.2. PEP 695: Cú Pháp Type Parameter Mới Tinh Giản
Thay vì phải import `TypeVar` và kế thừa `Generic[T]` dài dòng:
```python
# Cú pháp PEP 695 mới:
type MaDinhDanh = int | str

def tim_max[T](a: T, b: T) -> T:
    return a if a > b else b
```

### 1.3. Thông Báo Lỗi Thấu Hiểu Người Dùng (Better Error Messages)
- Gõ nhầm `import requsts` ➔ Python hỏi: *"Did you mean 'requests'?"*.
- Quên `import sys` mà đã dùng `sys.version` ➔ Python nhắc: *"NameError: name 'sys' is not defined. Did you forget to import 'sys'?"*.
- Gõ nhầm cú pháp `import a from b` (quen tay từ JavaScript) ➔ Python chỉ dẫn: *"Did you mean 'from b import a'?"*.

---

## 2. Chi Tiết Đột Phá Trên Python 3.13

### 2.1. PEP 703: Kỷ Nguyên Free-Threaded (Không GIL)
- Lần đầu tiên trong lịch sử, bạn có thể chạy đa luồng CPU-bound thực sự song song trên nhiều nhân mà không cần dùng `multiprocessing`.
- Kiểm tra trạng thái bằng `sys._is_gil_enabled()`.

### 2.2. Trình Dịch Động Copy-and-Patch JIT (PEP 744)
- Python 3.13 bổ sung nền tảng trình dịch **JIT Tier 2 thử nghiệm** (copy-and-patch): biên dịch các đoạn bytecode lặp nhiều lần sang mã máy CPU. Ở bản 3.13, JIT chủ yếu đặt nền móng kiến trúc (hiệu năng gần như ngang bằng interpreter chuẩn); các bước nhảy tốc độ thực tế (~7%–12%) mới đạt được ở các phiên bản sau như Python 3.15.

### 2.3. Trải Nghiệm REPL Dòng Lệnh Mới Hiện Đại (PyREPL)
Khi bạn gõ lệnh `python` trên Terminal của Python 3.13:
- Hỗ trợ chỉnh sửa code **nhiều dòng** tự nhiên bằng các phím mũi tên Lên/Xuống/Trái/Phải và hiển thị **traceback có màu sắc**.
- Bấm phím **F1** để xem tài liệu, phím **F2** để xem lịch sử lệnh không có prompt `>>>`, phím **F3** để vào chế độ dán (paste mode) không bị lỗi thụt lề (`IndentationError`).
- *(Lưu ý: Tính năng **Syntax Highlighting** tô màu cú pháp trực tiếp khi gõ trong REPL được bổ sung ở **Python 3.14**).*

### 2.4. PEP 702: Đánh Dấu Hàm Cũ Bằng `@warnings.deprecated`
```python
from warnings import deprecated

@deprecated("Hàm này cũ rồi! Hãy dùng tinh_toan_moi() nhé.")
def tinh_toan_cu(x):
    return x * 2
```
Khi người khác gọi hàm này, Python phát cảnh báo `DeprecationWarning` và các công cụ linter như Mypy hay Ruff sẽ tự động gạch ngang tên hàm trong VS Code!

---

## 3. Bảng Tóm Tắt Nhanh

| Tính năng | Phiên bản | Mã PEP | Lợi ích cho lập trình viên |
| :--- | :---: | :---: | :--- |
| F-strings lồng nhau không giới hạn | 3.12 | PEP 701 | Viết chuỗi định dạng phức tạp dễ dàng hơn |
| Cú pháp từ khóa `type` & Generic `[T]` | 3.12 | PEP 695 | Code gọn gàng, bỏ qua `TypeVar` |
| Bỏ khóa GIL (Free-threaded) | 3.13 | PEP 703 | Đa luồng CPU chạy song song đa nhân thật sự |
| Decorator `@deprecated` | 3.13 | PEP 702 | Quản lý nâng cấp mã nguồn chuẩn hóa |
| Copy-and-Patch JIT Compiler (nền tảng thử nghiệm) | 3.13 | PEP 744 | Đặt nền móng biên dịch mã máy cho các bản 3.14–3.15+ |
| REPL tương tác đa dòng (PyREPL) | 3.13 | - | Chỉnh sửa nhiều dòng, F1/F2/F3 paste mode mượt mà |

### Ví dụ INPUT / OUTPUT (từ `01_tinh_nang_python_312_313.py`)
```text
--- INPUT ---: danh_sach = ['Python', 'Rust', 'Golang'] với PEP 701 f-string lồng nháy kép
--- OUTPUT ---: Các ngôn ngữ được chọn: #PYTHON, #RUST, #GOLANG

--- INPUT ---: Gọi hàm có @warnings.deprecated: tinh_tong_cu(10, 20)
--- OUTPUT ---:
  * Kết quả tính: 30
  * Cảnh báo bắt được: Hàm 'tinh_tong_cu' sẽ bị khai tử trong bản tiếp theo. Hãy dùng sum()!
```

---

## 4. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Nhầm lẫn phạm vi hỗ trợ cú pháp PEP 695 & PEP 701
Nếu dự án của bạn vẫn cần chạy trên Python 3.10 hoặc 3.11 (ví dụ thư viện phát hành lên PyPI), dùng `type Alias = ...` hoặc f-string lồng dấu nháy trùng lặp sẽ gây `SyntaxError` trên các bản cũ. Luôn khai báo đúng `requires-python = ">=3.12"` trong `pyproject.toml`.

### ⚠️ Bẫy 2: Tưởng rằng bản Python 3.13 chuẩn đã tắt GIL mặc định
Bản cài đặt chuẩn (`python`) vẫn **BẬT GIL**. Chế độ không GIL yêu cầu bản build riêng (`python3.13t` ở 3.13, và được hỗ trợ chính thức từ 3.14 qua PEP 779).

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết hàm f-string lồng nhau với Python 3.12+
Cho một từ điển chứa giỏ hàng `{"Sách": 120000, "Bút": 15000, "Vở": 25000}`. Sử dụng tính năng mới của F-String (PEP 701) để in ra danh sách các món hàng định dạng `[Tên: Giá VND]` cách nhau bởi dấu phẩy chỉ trong đúng **một biểu thức f-string duy nhất**.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
gio_hang = {"Sách": 120000, "Bút": 15000, "Vở": 25000}

# Nhờ PEP 701, dùng nháy kép lồng nhau thoải mái:
chuoi_in = f"Giỏ hàng của bạn gồm: {", ".join([f"[{ten}: {gia:,} VND]" for ten, gia in gio_hang.items()])}"
print(chuoi_in)
# Kết quả: Giỏ hàng của bạn gồm: [Sách: 120,000 VND], [Bút: 15,000 VND], [Vở: 25,000 VND]
```
</details>

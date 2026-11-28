# 📘 BÀI 02: TÍNH NĂNG CHÍNH THỨC CỦA PYTHON 3.14 (2025) VÀ PYTHON 3.15 (2026)

---

## 🎯 Góc Nhìn Người Học: Khi Python Vừa An Toàn Hơn, Vừa Khởi Động Nhanh Như Chớp

Nếu Python 3.12–3.13 mở cánh cửa cú pháp hiện đại và thử nghiệm bỏ GIL, thì **Python 3.14 (phát hành 10/2025)** và **Python 3.15 (phát hành 10/2026)** là hai phiên bản trưởng thành rực rỡ nhất của CPython:
- **Python 3.14**: Giống như việc nâng cấp một chiếc xe thể thao với **hệ thống túi khí thông minh** (`t-strings` chống SQL Injection/XSS), **động cơ đa xi-lanh chính thức** (Free-threaded PEP 779 & Sub-interpreters PEP 734), **cốp nén siêu gọn** (`compression.zstd`), và **đánh giá kiểu lười** (`annotationlib`, PEP 649/749).
- **Python 3.15**: Giống như **chế độ khởi động tức thì (Instant-Start)** — chỉ nạp thư viện khi thực sự dùng (`lazy import`, PEP 810), chuẩn hóa **UTF-8 mặc định trên mọi hệ điều hành** (PEP 686), bổ sung kiểu bất biến **`frozendict`** (PEP 814) & **`sentinel`** (PEP 661), và tích hợp sẵn **máy đo nhịp tim siêu nhẹ Tachyon** (`profiling.sampling`, PEP 799) để soi hiệu năng ngay trên production!

---

## 1. Bảng Tổng Hợp Các PEP Chính Thức Của Python 3.14 & Python 3.15

| Phiên bản | Mã PEP | Tính năng chính thức | Lợi ích thực tế |
| :---: | :---: | :--- | :--- |
| **3.14** | **PEP 649 / 749** | Deferred Evaluation of Annotations & `annotationlib` | Không còn lỗi Forward Reference; tăng tốc khởi động; lấy annotation qua `Format.VALUE`, `FORWARDREF`, `STRING` |
| **3.14** | **PEP 750** | Template Strings (`t"..."`, `string.templatelib`) | Tạo chuỗi mẫu an toàn để tự escape HTML/SQL, chặn tận gốc XSS & SQL Injection |
| **3.14** | **PEP 779** | Free-Threaded Python chính thức được hỗ trợ (Phase II) | Không còn ở mức experimental; hệ sinh thái wheel & công cụ hỗ trợ chính thức |
| **3.14** | **PEP 734** | Multiple Interpreters (`concurrent.interpreters`, `InterpreterPoolExecutor`) | Chạy song song nhiều sub-interpreter trong 1 tiến trình |
| **3.14** | **PEP 784** | Nén Zstandard tích hợp (`compression.zstd`) | Nén nhanh và tỷ lệ nén tốt hơn `gzip`/`zlib`, không cần cài thư viện ngoài |
| **3.14** | **PEP 758 / 765 / 768** | `except A, B:` không cần ngoặc; cấm `return/break` trong `finally`; External Debugger API | Code gọn hơn, ít bug ngầm, gỡ lỗi từ xa an toàn (`sys.remote_exec`) |
| **3.14** | *DX / Stdlib* | REPL Syntax Highlighting gốc, CLI có màu (`unittest`, `argparse`, `json`), UUID v6/v7/v8 | Trải nghiệm terminal mượt mà, tạo UUID sắp xếp theo thời gian (`uuid7`) |
| **3.15** | **PEP 810** | Explicit Lazy Imports (`lazy import ...`) | Chỉ nạp module nặng khi thực sự truy cập ➔ tăng tốc khởi động CLI/App vượt trội |
| **3.15** | **PEP 814** | Built-in `frozendict` | Từ điển bất biến, hashable — dùng được làm key của `dict` hoặc phần tử của `set` |
| **3.15** | **PEP 661** | Built-in `sentinel` | Tạo giá trị đánh dấu duy nhất (thay cho mẹo `_MISSING = object()` khó debug) |
| **3.15** | **PEP 686** | **UTF-8 Mode mặc định toàn cục** (`sys.flags.utf8_mode == 1`) | Chấm dứt ác mộng lỗi encoding `cp1252` trên Windows khi mở file text |
| **3.15** | **PEP 799** | Gói `profiling.sampling` & **Tachyon Profiler** | Sampling profiler tần số cao chi phí cực thấp ngay trong thư viện chuẩn |
| **3.15** | **PEP 798** | Unpacking trong comprehension (`[*x for x in ...]`) | Trải phẳng danh sách/tập hợp/dict trực tiếp ngay trong comprehension |
| **3.15** | **PEP 728 / 747 / 800** | Typing nâng cao (`TypedDict` extra items, `TypeForm`, Disjoint Bases) | Kiểm tra kiểu tĩnh chính xác hơn cho framework & thư viện |
| **3.15** | **PEP 803 / 820 / 793 / 831** | Stable ABI cho Free-Threaded, Frame Pointers mặc định, JIT nhanh hơn ~7–12% | Tăng tốc thực thi và cải thiện khả năng profiling cấp hệ thống |

---

## 2. Chi Tiết & Cú Pháp Các Tính Năng Quan Trọng Nhất

### 2.1. Python 3.14: `annotationlib` & Trì Hoãn Đánh Giá Kiểu (PEP 649 / 749)

Từ Python 3.14, chú thích kiểu không còn bị đánh giá ngay khi định nghĩa hàm/lớp mà được hoãn lại cho đến khi thực sự cần đọc. Module chuẩn `annotationlib` cung cấp hàm `get_annotations()` với các định dạng thuộc `annotationlib.Format`:

```mermaid
flowchart TD
    Func["Hàm: def tinh(x: int) -> str: ..."] --> AnnLib["annotationlib.get_annotations(tinh, format=...)"]
    AnnLib --> F1["Format.VALUE\n{'x': int, 'return': str}\n(Đánh giá ra kiểu thật)"]
    AnnLib --> F2["Format.FORWARDREF\n(Trả về ForwardRef nếu kiểu chưa định nghĩa)"]
    AnnLib --> F3["Format.STRING\n{'x': 'int', 'return': 'str'}\n(Chuỗi văn bản biểu diễn kiểu)"]
```

```python
import annotationlib

def xu_ly_giao_dich(tai_khoan_id: int, so_tien: float) -> dict[str, str | float]:
    return {"id": str(tai_khoan_id), "amount": so_tien}

print(annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.VALUE))
print(annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.STRING))
```

### 2.2. Python 3.14: Template Strings `t"..."` (PEP 750)
Khác với `f-string` (nối ngay thành `str`), `t-string` trả về đối tượng `string.templatelib.Template` tách biệt phần chuỗi tĩnh (`strings`) và các biểu thức nội suy (`interpolations`), giúp bạn tự làm sạch dữ liệu trước khi ghép:

```python
import html
from string.templatelib import Template

def render_html_an_toan(tpl: Template) -> str:
    ket_qua: list[str] = []
    for phan in tpl:
        if isinstance(phan, str):
            ket_qua.append(phan)
        else:
            # Tự động escape mọi dữ liệu người dùng truyền vào!
            ket_qua.append(html.escape(str(phan.value)))
    return "".join(ket_qua)

user_input = "<script>alert('XSS')</script>"
print(render_html_an_toan(t"<p>Xin chào {user_input}</p>"))
# <p>Xin chào &lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;</p>
```

### 2.3. Python 3.14: Nén Zstandard Gốc (`compression.zstd` - PEP 784)
```python
from compression import zstd

du_lieu = b"Python 3.14/3.15 ho tro Zstandard native! " * 50
da_nen = zstd.compress(du_lieu)
giai_nen = zstd.decompress(da_nen)
assert giai_nen == du_lieu
```

### 2.4. Python 3.15: `lazy import`, `frozendict`, `sentinel`, Unpacking Comprehension & UTF-8 Mặc Định
```python
# 1. PEP 810: Explicit Lazy Import (chỉ nạp module khi thực sự chạm tới)
lazy import json

# 2. PEP 814: Built-in frozendict (bất biến, hashable)
cau_hinh = frozendict({"host": "localhost", "port": 8080})
cache = {cau_hinh: "OK"}  # Dùng làm key của dict hoàn toàn hợp lệ!

# 3. PEP 661: Built-in sentinel
CHUA_TRUYEN = sentinel("CHUA_TRUYEN")

# 4. PEP 798: Unpacking ngay trong comprehension
nhom = [[1, 2], [3, 4], [5]]
trai_phang = [*sub for sub in nhom]  # [1, 2, 3, 4, 5]
```

---

## 3. Ví Dụ INPUT / OUTPUT Chi Tiết (từ `02_tinh_nang_python_314_315.py`)

```text
--- INPUT ---: Phân tích annotationlib, t-strings, compression.zstd và tính năng Python 3.15
--- OUTPUT ---:
[1. annotationlib (PEP 649/749)]
  * Format.VALUE     : {'tai_khoan_id': <class 'int'>, 'so_tien': <class 'float'>, 'return': dict[str, str | float]}
  * Format.FORWARDREF: {'tai_khoan_id': <class 'int'>, 'so_tien': <class 'float'>, 'return': dict[str, str | float]}
  * Format.STRING    : {'tai_khoan_id': 'int', 'so_tien': 'float', 'return': 'dict[str, str | float]'}

[2. Template Strings (PEP 750)]
  * HTML an toàn: <p>Xin chào &lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;</p>

[3. Zstandard (PEP 784)]
  * Gốc: 2,100 bytes -> Sau nén zstd: ~56 bytes (Khớp 100% sau giải nén)

[4. Python 3.15 (PEP 810, 814, 661, 798, 686, 799)]
  * frozendict hashable: OK | Unpacking comprehension: [1, 2, 3, 4, 5]
  * UTF-8 Mode (PEP 686): 1 | profiling.sampling (Tachyon): Sẵn sàng
```

---

## 4. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Nhầm `annotationlib.Format.SOURCE` với `Format.STRING`
Trong bản nháp cũ của PEP 649 từng có tên `Format.SOURCE`, nhưng bản chính thức trong Python 3.14 & 3.15 đã đổi tên thành **`annotationlib.Format.STRING`**. Gọi `Format.SOURCE` sẽ gây `AttributeError`!

### ⚠️ Bẫy 2: Tưởng rằng `t"..."` tự động chống XSS/SQL Injection mà không cần hàm xử lý
`t-string` chỉ tạo ra đối tượng `Template` giữ cấu trúc tách biệt; **bản thân nó không tự escape chuỗi**. Bạn phải truyền `Template` qua một hàm xử lý chuyên biệt (như `render_html_an_toan` hoặc driver SQL hỗ trợ `Template`).

### ⚠️ Bẫy 3: Lỗi `ImportError` bị trì hoãn khi dùng `lazy import` (PEP 810)
Khi dùng `lazy import module_khong_ton_tai`, câu lệnh import ở đầu file **không báo lỗi ngay lúc khởi động** mà chỉ ném `ModuleNotFoundError` ở dòng code đầu tiên thực sự truy cập biến đó. Do đó, hãy cẩn thận khi đặt `lazy import` cho các thư viện bắt buộc cần kiểm tra sớm.

### ⚠️ Bẫy 4: Cố chỉnh sửa `frozendict` như `dict` thường
`frozendict` là bất biến (immutable): thao tác `fd["k"] = 1` sẽ ném `TypeError`. Khi cần bản cập nhật mới, hãy dùng toán tử hợp nhất: `fd_moi = fd | {"k": 1}`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết hàm trích xuất annotation tương thích đa phiên bản
Viết hàm `kiem_tra_ho_tro_typing(doi_tuong)` dùng `annotationlib.get_annotations(..., format=annotationlib.Format.STRING)` trên Python 3.14+ và tự fallback về `getattr(doi_tuong, "__annotations__", {})` trên Python cũ hơn.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def kiem_tra_ho_tro_typing(doi_tuong):
    try:
        import annotationlib
        return annotationlib.get_annotations(
            doi_tuong, format=annotationlib.Format.STRING
        )
    except ImportError:
        return getattr(doi_tuong, "__annotations__", {})

def ham_test(a: int, b: str) -> bool:
    return True

print("Annotations dạng chuỗi:", kiem_tra_ho_tro_typing(ham_test))
# {'a': 'int', 'b': 'str', 'return': 'bool'}
```
</details>

---

### 📝 Bài tập 2: Dùng `frozendict` (PEP 814) làm khóa bộ nhớ đệm (Cache Key)
Viết hàm `tao_khoa_cache(params: dict[str, int | str]) -> frozendict` chuyển từ điển tham số truy vấn thành `frozendict` để lưu kết quả vào một `dict` cache, đồng thời dùng unpacking comprehension (PEP 798) để trải phẳng danh sách kết quả `[[10, 20], [30], [40, 50]]`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
cache: dict[frozendict, list[int]] = {}

tham_so = frozendict({"page": 1, "limit": 20})
nhom_ket_qua = [[10, 20], [30], [40, 50]]

# PEP 798: Trải phẳng trực tiếp trong list comprehension
cache[tham_so] = [*nhom for nhom in nhom_ket_qua]

print("Kết quả từ cache:", cache[frozendict({"limit": 20, "page": 1})])
# Kết quả từ cache: [10, 20, 30, 40, 50]
```
</details>

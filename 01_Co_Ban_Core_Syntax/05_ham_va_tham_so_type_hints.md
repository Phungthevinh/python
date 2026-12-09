# 📘 BÀI 05: HÀM, QUY CHUẨN THAM SỐ (/ VÀ *), ARGS, KWARGS VÀ TYPE HINTS HIỆN ĐẠI

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ mổ xẻ tường tận mọi khía cạnh chuyên sâu về Hàm trong Python hiện đại:
1. **Bản chất của Hàm, phân biệt rõ `return` và `print()`**.
2. **Quy chuẩn kiểm soát tham số nâng cao (PEP 570):**
   - Dấu gạch chéo `/`: Tham số chỉ nhận theo vị trí (Positional-only).
   - Dấu hoa thị `*`: Tham số bắt buộc phải đặt tên (Keyword-only).
3. **Đóng gói và giải nén linh hoạt với `*args` (Tuple) và `**kwargs` (Dictionary)**.
4. **Quy định kiểu dữ liệu tham số khi viết hàm (Type Hints chi tiết từ A-Z):**
   - Cú pháp cơ bản cho tham số đầu vào và giá trị trả về.
   - Bảng quy chuẩn kiểu nguyên thủy (`int`, `float`, `str`, `bool`) và cấu trúc tập hợp (`list`, `dict`, `tuple`, `set`).
   - Kiểu kết hợp nhiều loại (Union `|`) và kiểu tùy chọn khuyết thiếu (Optional `| None`).
   - Bản chất: Tại sao Type Hints không chặn lỗi lúc chạy và cách kiểm tra nghiêm ngặt với `isinstance()`.
5. **Cú pháp định nghĩa kiểu dữ liệu tĩnh hiện đại chuẩn Python 3.12 - 3.15 (PEP 695):**
   - Từ khóa `type` định nghĩa biệt danh kiểu (Type Alias).
   - Hàm Generic `def f[T](x: T)`.
6. **Các Type Hints nâng cao thực chiến (`typing` & `collections.abc`):**
   - `Any`, `Callable`, `Literal`, `TypedDict`, `Final`, `Self`.
7. **Cạm bẫy giá trị mặc định khả biến (Mutable Default Argument Pitfall)**.

---

## 💡 1. Bản Chất Của Hàm & Phân Biệt `return` vs `print()`

### 1.1. Máy xay sinh tố & Chiếc ly thành phẩm
Hàm (`def`) là một cỗ máy xử lý dữ liệu:
- Bạn truyền nguyên liệu vào qua **Tham số (Parameters)**.
- Thân hàm thực hiện các bước tính toán.
- Lệnh **`return`** chính là hành động rót ly nước ép thành phẩm trao tận tay cho bạn!

### 1.2. Tại sao người mới hay nhầm `print()` và `return`?
- **`print()`**: Giống như bạn bật đèn chiếu hình ảnh chiếc ly nước lên tường. Bạn nhìn thấy nó, nhưng **bạn không thể uống được, không thể cầm chiếc ly đó đổ vào bình khác được**!
- **`return`**: Trao tận tay vật thể thật. Bạn có thể gán nó vào biến khác, lưu vào Database, hoặc lấy nó cộng trừ tiếp!

```python
def tinh_tong_print(a, b):
    print(a + b)  # Chỉ in lên terminal rồi biến mất

def tinh_tong_return(a, b):
    return a + b  # Trao kết quả thật cho chương trình

x = tinh_tong_print(2, 3)   # In số 5 ra màn hình, nhưng biến x nhận giá trị rỗng (None)!
y = tinh_tong_return(2, 3)  # Biến y nhận được số 5 thật. Có thể lấy y * 10 = 50!
```

---

## 🛑 2. Kiểm Soát Tham Số Nâng Cao: Dấu `/` Và Dấu `*` (PEP 570)

Nhiều người mới đọc code Python 3.8+ thấy xuất hiện dấu gạch chéo `/` hoặc dấu sao `*` đứng bơ vơ giữa các tham số và không hiểu gì cả:

```python
def cau_hinh(ip, port, /, che_do="TCP", *, timeout=30, ma_hoa=True):
    pass
```

```text
               Dấu /                             Dấu *
                 │                                 │
   ip, port      │          che_do                 │     timeout, ma_hoa
  ───────────────┼─────────────────────────────────┼─────────────────────────
  BẮT BUỘC chỉ   │  Muốn truyền kiểu gì cũng được  │  BẮT BUỘC phải đặt tên
  truyền vị trí  │  (vị trí hoặc đặt tên đều xong) │  (Keyword-only)
```

### 2.1. Phía trước dấu `/` (Positional-only):
- Bạn **KHÔNG ĐƯỢC PHÉP** ghi tên tham số khi gọi hàm.
- `cau_hinh("127.0.0.1", 8080)` ➔ ✅ Hợp lệ.
- `cau_hinh(ip="127.0.0.1", port=8080)` ➔ ❌ **Lỗi ngay:** `TypeError: cau_hinh() got some positional-only arguments passed as keyword arguments`.
- **Mục đích:** Giúp lập trình viên sau này có thể đổi tên biến nội bộ `ip` thành `dia_chi_ip` mà không làm hỏng code của người dùng gọi hàm!

### 2.2. Phía sau dấu `*` (Keyword-only):
- Bạn **BẮT BUỘC PHẢI** ghi rõ tên tham số khi gọi hàm!
- `cau_hinh("127.0.0.1", 8080, timeout=15)` ➔ ✅ Hợp lệ.
- `cau_hinh("127.0.0.1", 8080, "TCP", 15)` ➔ ❌ **Lỗi ngay:** Không được truyền 15 theo vị trí!
- **Mục đích:** Ép người gọi hàm phải viết tường minh tên tham số, tránh nhầm lẫn tai hại (ví dụ nhầm giữa `timeout` và `so_lan_thu_lai`).

---

## 🎒 3. Đóng Gói Tham Số Bất Kỳ: `*args` Và `**kwargs`

Khi bạn không biết trước người dùng sẽ truyền vào bao nhiêu tham số:

### 3.1. `*args` (Thu gom các tham số vị trí vào một `Tuple`):
```python
def tinh_tong_tat_ca(*so):
    # Biến 'so' sẽ là một tuple chứa toàn bộ các số được truyền vào
    print(f"Dữ liệu nhận được: {so} (Kiểu: {type(so).__name__})")
    return sum(so)

tinh_tong_tat_ca(1, 2, 3, 4, 5)  # Nhận vào tuple: (1, 2, 3, 4, 5)
```

### 3.2. `**kwargs` (Thu gom các tham số có đặt tên vào một `Dictionary`):
```python
def in_ho_so(**thong_tin):
    # Biến 'thong_tin' sẽ là một Dictionary chứa các cặp khóa: giá trị
    for k, v in thong_tin.items():
        print(f"  * {k}: {v}")

in_ho_so(ten="Minh", tuoi=25, vi_tri="Developer")
# Nhận vào dict: {'ten': 'Minh', 'tuoi': 25, 'vi_tri': 'Developer'}
```

---

## 🏷️ 4. Quy Định Kiểu Dữ Liệu Tham Số Khi Viết Hàm (Type Hints) Chi Tiết Từ A-Z

### 4.1. Type Hints là gì? Tại sao người mới bắt buộc phải dùng?
Python vốn là ngôn ngữ **kiểu động (Dynamically Typed)**: bạn tạo biến hay viết hàm mà không cần chỉ định kiểu dữ liệu. Trước đây, một hàm thường được viết như sau:
```python
def tinh_tong(a, b):
    return a + b
```
Hàm trên trông có vẻ đơn giản, nhưng nếu người khác (hoặc chính bạn sau vài tháng) đọc lại:
- Không ai biết `a` và `b` nên truyền vào số nguyên, số thực, chuỗi văn bản hay một danh sách?
- Nếu người gọi truyền nhầm `tinh_tong(10, "5")`, chương trình sẽ sập với lỗi `TypeError: unsupported operand type(s) for +: 'int' and 'str'`.

👉 **Type Hints (Gợi ý kiểu dữ liệu)** ra đời từ Python 3.5 và được hoàn thiện vượt bậc ở Python 3.10 - 3.15 để giải quyết triệt để vấn đề này.

```mermaid
flowchart LR
    A["Không có Type Hints\ndef tinh_luong(luong, thuong):"] --> B["❌ Không biết kiểu dữ liệu\n❌ IDE không nhắc code\n❌ Dễ truyền nhầm dẫn đến crash"]
    C["Có Type Hints\ndef tinh_luong(luong: float, thuong: float = 0.0) -> float:"] --> D["✅ Tự giải thích rõ ràng\n✅ IDE tự động gợi ý hàm\n✅ mypy bắt lỗi trước khi chạy"]
```

### 4.2. Cú pháp cơ bản của Type Hints
Cú pháp tiêu chuẩn khi định nghĩa hàm có quy định kiểu dữ liệu:

```python
def ten_ham(tham_so_1: kieu_1, tham_so_2: kieu_2 = gia_tri_mac_dinh) -> kieu_tra_ve:
    #       └─────┬─────┘         └────────┬────────┘                └──────┬──────┘
    #    Tham số 1: kiểu 1      Tham số 2 có giá trị mặc định       Kiểu dữ liệu trả về
    pass
```

Trong đó:
- Dấu hai chấm `:` đi sau tên tham số dùng để quy định **kiểu dữ liệu đầu vào**.
- Dấu mũi tên `->` trước dấu hai chấm kết thúc dòng `def` quy định **kiểu dữ liệu trả về**.
- Dấu bằng `=` dùng khi tham số có giá trị mặc định (đặt sau kiểu dữ liệu).

#### Ví dụ với các kiểu dữ liệu nguyên thủy cơ bản:
```python
def tinh_chi_so_bmi(can_nang_kg: float, chieu_cao_m: float) -> float:
    """Tính chỉ số khối cơ thể BMI từ cân nặng (kg) và chiều cao (m)."""
    return can_nang_kg / (chieu_cao_m ** 2)

def kiem_tra_du_tuoi(tuoi: int) -> bool:
    """Kiểm tra xem người dùng đã đủ 18 tuổi hay chưa."""
    return tuoi >= 18

def chao_mung(ho_ten: str, so_lan: int = 1) -> None:
    """In lời chào lặp lại so_lan lần. Hàm không return giá trị nên ghi là -> None."""
    for _ in range(so_lan):
        print(f"Xin chào, {ho_ten}!")
```

### 4.3. Bảng quy chuẩn Type Hints cho các kiểu dữ liệu phổ biến

| Kiểu dữ liệu | Cú pháp Type Hint | Ý nghĩa & Ví dụ minh họa |
| :--- | :--- | :--- |
| **Số nguyên** | `int` | `so_luong: int = 5` |
| **Số thực** | `float` | `ti_le: float = 0.05` |
| **Chuỗi ký tự** | `str` | `ten_tep: str = "data.csv"` |
| **Boolean** | `bool` | `kich_hoat: bool = True` |
| **Không trả về** | `None` | `-> None` (thường dùng cho hàm chỉ in hoặc ghi file) |
| **Danh sách** | `list[kiểu]` | `danh_sach_diem: list[float]` (chứa toàn số thực) |
| **Từ điển** | `dict[kiểu_key, kiểu_value]` | `bang_gia: dict[str, int]` (khóa là tên, giá trị là tiền) |
| **Bộ cố định** | `tuple[kiểu_1, kiểu_2]` | `toa_do: tuple[int, int]` (chứa đúng 2 số nguyên x, y) |
| **Bộ độ dài tùy ý**| `tuple[kiểu, ...]` | `day_so: tuple[int, ...]` (chứa nhiều số nguyên) |
| **Tập hợp** | `set[kiểu]` | `ma_da_xem: set[str]` (tập hợp các chuỗi không trùng lặp) |

### 4.4. Các trường hợp thực tế thường gặp

#### 1. Một tham số chấp nhận NHIỀU kiểu dữ liệu (Toán tử `|` - Union Type)
Từ Python 3.10+, bạn dùng dấu gạch đứng `|` để biểu diễn *"kiểu A hoặc kiểu B"*:
```python
# id_nguoi_dung có thể là số nguyên (1024) hoặc chuỗi mã thẻ ("NV-1024")
def tim_nguoi_dung(id_nguoi_dung: int | str) -> dict[str, str]:
    return {"id": str(id_nguoi_dung), "status": "Active"}
```

#### 2. Tham số có thể nhận giá trị rỗng `None` (Optional / Nullable)
Khi một tham số không bắt buộc và có thể là `None`:
```python
# ghi_chu có thể là một chuỗi văn bản, hoặc None nếu không có ghi chú
def tao_don_hang(ma_san_pham: str, ghi_chu: str | None = None) -> dict:
    return {"ma": ma_san_pham, "note": ghi_chu or "Không có"}
```

#### 3. Quy định kiểu cho danh sách các đối tượng hoặc lồng nhau (Nested Types)
```python
# Danh sách chứa các từ điển sinh viên
sinh_vien_list: list[dict[str, str | float]] = [
    {"ten": "Nam", "diem": 9.5},
    {"ten": "Lan", "diem": 8.0}
]
```

---

### 4.5. ⚠️ Hiểu Lầm Lớn Nhất Về Type Hints & Cách Kiểm Tra Thật Lúc Chạy (Runtime)

> [!WARNING]
> **Type Hints KHÔNG TỰ ĐỘNG CHẶN LỖI khi chương trình đang chạy!**
> Python được thiết kế để giữ nguyên tốc độ thực thi, do đó trình thông dịch Python **bỏ qua hoàn toàn các chú thích Type Hints lúc chạy**:
> ```python
> def tinh_gap_doi(x: int) -> int:
>     return x * 2
> 
> # Bạn cố tình truyền chuỗi:
> print(tinh_gap_doi("Python")) 
> # Vẫn chạy được và in ra: "PythonPython"! (Vì chuỗi nhân 2 là nhân bản chuỗi)
> ```

#### Vậy Type Hints có tác dụng gì nếu Python không tự chặn?
1. **IDE (VS Code, PyCharm)**: Báo gạch đỏ ngay dưới chân dòng code bạn viết sai kiểu và tự động bật gợi ý hàm (Autocompletion) chính xác 100%.
2. **Công cụ kiểm tra tĩnh (Mypy, Ruff, Pyright)**: Giúp quét toàn bộ dự án trước khi đưa lên máy chủ sản phẩm:
   ```bash
   mypy chuong_trinh.py
   # mypy sẽ báo lỗi: Argument 1 to "tinh_gap_doi" has incompatible type "str"; expected "int"
   ```
3. **Nếu bạn muốn BẮT BUỘC CHẶN LỖI NGAY LÚC CHẠY (Runtime Validation)**: Hãy kết hợp thêm hàm `isinstance()`:
   ```python
   def tinh_gap_doi_nghiem_ngat(x: int) -> int:
       if not isinstance(x, int):
           raise TypeError(f"Tham số 'x' bắt buộc phải là kiểu int, nhưng bạn truyền vào: {type(x).__name__}")
       return x * 2
   ```

---

### 4.6. Cú Pháp Khai Báo Kiểu Hiện Đại Nhất Chuẩn Python 3.12 - 3.15 (PEP 695)

Python 3.12+ giới thiệu cú pháp tinh gọn nhất lịch sử với từ khóa `type` và hàm Generic:

#### 1. Định nghĩa biệt danh kiểu (Type Alias) bằng từ khóa `type`:
Thay vì phải viết lặp lại các kiểu dài dòng:
```python
# Tạo kiểu dữ liệu riêng biệt có tên gọi dễ nhớ
type MaDinhDanh = int | str
type DanhSachDiem = list[float]
type HoSoNhanVien = dict[str, str | int]

def xu_ly_ho_so(nhan_vien: HoSoNhanVien) -> MaDinhDanh:
    return nhan_vien["id"]
```

#### 2. Cú pháp hàm Generic hiện đại `[T]`:
Khi hàm có thể nhận nhiều kiểu khác nhau nhưng kiểu đầu vào và kiểu đầu ra phải đồng nhất:
```python
# Cú pháp PEP 695: def ten_ham[T](tham_so: T) -> T:
def lay_phan_tu_dau_tien[T](danh_sach: list[T]) -> T | None:
    """Nếu truyền vào list[int] -> trả về int. Nếu truyền list[str] -> trả về str!"""
    if danh_sach:
        return danh_sach[0]
    return None

so = lay_phan_tu_dau_tien([1, 2, 3])       # IDE hiểu 'so' có kiểu int
chu = lay_phan_tu_dau_tien(["a", "b", "c"]) # IDE hiểu 'chu' có kiểu str
```

---

### 4.7. Các Type Hints Nâng Cao Thực Chiến (`Any`, `Callable`, `Literal`, `TypedDict`, `Final`, `Self`)

Khi đi vào các dự án thực tế (API, Backend, xử lý dữ liệu), bạn sẽ thường xuyên gặp 6 công cụ gợi ý kiểu rất mạnh sau:

#### 1. `Any` — Chấp nhận mọi kiểu dữ liệu (tắt kiểm tra kiểu)
Dùng khi dữ liệu đầu vào thực sự không thể đoán trước (như payload JSON thô chưa parse). *Lưu ý: không nên lạm dụng vì sẽ mất lợi ích bắt lỗi của Type Hint.*
```python
from typing import Any

def ghi_log_tho(du_lieu: Any) -> None:
    print(f"[RAW LOG] {du_lieu!r}")
```

#### 2. `Callable` — Gợi ý kiểu cho một HÀM được truyền làm tham số (Callback)
Cú pháp: `Callable[[Kiểu_tham_số_1, Kiểu_tham_số_2], Kiểu_trả_về]` (import từ `collections.abc` theo chuẩn Python 3.9+).
```python
from collections.abc import Callable

# Tham số 'phep_tinh' là một hàm nhận 2 số int và trả về 1 số int
def thuc_hien_phep_tinh(a: int, b: int, phep_tinh: Callable[[int, int], int]) -> int:
    return phep_tinh(a, b)

kq = thuc_hien_phep_tinh(10, 5, lambda x, y: x + y)  # 15
```

#### 3. `Literal` — Giới hạn biến chỉ nhận một tập giá trị cố định
Giúp IDE tự động gợi ý các lựa chọn hợp lệ và báo lỗi nếu truyền chuỗi lạ.
```python
from typing import Literal

def mo_ket_noi(che_do: Literal["READ", "WRITE", "APPEND"]) -> str:
    return f"Đang mở kết nối ở chế độ: {che_do}"

mo_ket_noi("READ")    # ✅ Hợp lệ
# mo_ket_noi("DELETE") # ❌ mypy/IDE cảnh báo ngay vì không nằm trong Literal
```

#### 4. `TypedDict` — Quy định cấu trúc chi tiết từng key cho Dictionary
Thay vì ghi chung chung `dict[str, Any]`, `TypedDict` giúp định rõ mỗi key phải có kiểu gì (cực kỳ hữu ích khi làm việc với JSON / API).
```python
from typing import TypedDict

class HoSoSanPham(TypedDict):
    ma_sp: str
    gia_ban: float
    con_hang: bool

sp: HoSoSanPham = {"ma_sp": "SP01", "gia_ban": 150_000.0, "con_hang": True}
```

#### 5. `Final` — Đánh dấu hằng số không được phép gán lại
```python
from typing import Final

SO_LAN_THU_TOI_DA: Final[int] = 3
# SO_LAN_THU_TOI_DA = 5  # ❌ mypy/IDE báo lỗi: Cannot assign to final name
```

#### 6. `Self` (Python 3.11+) — Kiểu trả về chính đối tượng hiện tại (Method Chaining)
```python
from typing import Self

class CauHinhBuilder:
    def __init__(self) -> None:
        self.du_lieu: dict[str, str] = {}

    def dat_gia_tri(self, khoa: str, gia_tri: str) -> Self:
        self.du_lieu[khoa] = gia_tri
        return self  # Trả về chính đối tượng để gọi nối chuỗi .dat_gia_tri(...).dat_gia_tri(...)
```

---

## ⚠️ 5. Cạm Bẫy Kinh Điển: Mutable Default Argument

> [!CAUTION]
> **Đây là câu hỏi kiểm tra lập trình viên Python số 1 thế giới:**
> ```python
> # ❌ SAI LẦM NGUY HIỂM:
> def them_hoc_sinh(ten: str, danh_sach: list = []):
>     danh_sach.append(ten)
>     return danh_sach
> 
> lop1 = them_hoc_sinh("An")      # In ra: ['An']
> lop2 = them_hoc_sinh("Bình")    # In ra: ['An', 'Bình']  <-- ỦA SAO LẠI CÓ AN Ở ĐÂY?
> ```
> **Tại sao lại xảy ra hiện tượng này?**  
> Vì trong Python, giá trị mặc định của tham số hàm **chỉ được tạo ra đúng 1 lần duy nhất trong RAM lúc máy tính đọc định nghĩa hàm**. Do đó, tất cả các lần gọi hàm sau đều xài chung **đúng 1 cái list cũ đó**!
> 
> **Cách viết chuẩn mực 100%:**
> ```python
> def them_hoc_sinh(ten: str, danh_sach: list | None = None):
>     if danh_sach is None:
>         danh_sach = []  # Tạo một danh sách mới độc lập cho mỗi lần gọi
>     danh_sach.append(ten)
>     return danh_sach
> ```

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 05_ham_va_tham_so_type_hints.py

# 0. Type Hints căn bản & Union Types
def tinh_chi_so_bmi(can_nang_kg: float, chieu_cao_m: float) -> float:
    return can_nang_kg / (chieu_cao_m ** 2)

def tao_ho_so(ma_id: int | str, ghi_chu: str | None = None) -> dict[str, str]:
    return {"id": str(ma_id), "note": ghi_chu or "Không có ghi chú"}

def cong_hai_so_nghiem_ngat(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError(f"Cả a và b bắt buộc là số nguyên (int)!")
    return a + b

# 1. Cú pháp Type statement (PEP 695)
type DinhDanh = int | str
type DanhSachDiem = list[float]


# 2. Hàm Generic PEP 695
def tinh_trung_binh[T: (int, float)](danh_sach: list[T]) -> float:
    if not danh_sach:
        return 0.0
    return sum(danh_sach) / len(danh_sach)


# 3. Hàm kiểm soát tham số PEP 570 với / và *
def cau_hinh_ket_noi(
    ip: str,
    port: int,
    /,                       # Trước /: Positional-only
    che_do: str = "TCP",
    *,                       # Sau *: Keyword-only
    timeout: int = 30,
    ma_hoa: bool = True
) -> dict[str, str | int | bool]:
    return {
        "endpoint": f"{ip}:{port}",
        "che_do": che_do,
        "timeout_s": timeout,
        "ma_hoa": ma_hoa
    }


# 4. Hàm linh hoạt với *args và **kwargs
def ghi_nhat_ky(su_kien: str, *thong_tin_bo_sung: str, **metadata: str | int) -> str:
    dong_log = f"[LOG] {su_kien}"
    if thong_tin_bo_sung:
        dong_log += f" | Bổ sung: {', '.join(thong_tin_bo_sung)}"
    if metadata:
        meta_str = ", ".join(f"{k}={v}" for k, v in metadata.items())
        dong_log += f" | Metadata: [{meta_str}]"
    return dong_log


# --- THỰC THI KIỂM THỬ ĐẦU VÀO VÀ ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 05: HÀM, QUY CHUẨN THAM SỐ VÀ TYPE HINTS HIỆN ĐẠI")
    print("=" * 70)

    # 0. Type Hints demo
    print("\n--- 0. TYPE HINTS CĂN BẢN VÀ UNION TYPES ---")
    bmi = tinh_chi_so_bmi(68.5, 1.72)
    print(f"--- INPUT --- : can_nang_kg=68.5, chieu_cao_m=1.72")
    print(f"--- OUTPUT ---: BMI = {bmi:.2f}")

    ho_so1 = tao_ho_so(1001, "Nhân viên mới")
    ho_so2 = tao_ho_so("NV-2002")
    print(f"Hồ sơ 1 (ID int): {ho_so1}")
    print(f"Hồ sơ 2 (ID str, ghi_chu mặc định None): {ho_so2}")

    tong = cong_hai_so_nghiem_ngat(15, 25)
    print(f"Cộng nghiêm ngặt: 15 + 25 = {tong}")

    # 1. Generic demo
    print("\n--- 1. HÀM GENERIC PYTHON 3.12+ (PEP 695) ---")
    diem_thi = [8.5, 9.0, 7.5, 10.0]
    print(f"--- INPUT --- : {diem_thi}")
    dtb = tinh_trung_binh(diem_thi)
    print(f"--- OUTPUT ---: Điểm trung bình = {dtb:.2f}")

    # 2. Positional-only và Keyword-only demo
    print("\n--- 2. THAM SỐ VỊ TRÍ (/) VÀ BẮT BUỘC ĐẶT TÊN (*) ---")
    print("--- INPUT --- : ip='192.168.1.1', port=8080, che_do='HTTP', timeout=15, ma_hoa=True")
    ket_noi = cau_hinh_ket_noi("192.168.1.1", 8080, "HTTP", timeout=15, ma_hoa=True)
    print("--- OUTPUT ---:")
    for k, v in ket_noi.items():
        print(f"   {k:<12}: {v}")

    # 3. *args và **kwargs demo
    print("\n--- 3. LINH HOẠT VỚI *ARGS VÀ **KWARGS ---")
    print("--- INPUT --- : su_kien='UserLogin', 'IP: 10.0.0.1', 'Device: Mac', user_id=402, status='SUCCESS'")
    log_output = ghi_nhat_ky(
        "UserLogin",
        "IP: 10.0.0.1", "Device: Mac",
        user_id=402, status="SUCCESS"
    )
    print(f"--- OUTPUT ---: {log_output}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

---

## 📝 7. Bài Tập Thực Hành Tự Luyện

### 📝 Bài tập 1: Hàm tính hóa đơn với Positional-Only và Keyword-Only
Viết hàm `tinh_hoa_don(gia_goc: float, so_luong: int, /, *, chiet_khau_phan_tram: float = 0.0, thue_vat: float = 0.08) -> float`:
1. `gia_goc` và `so_luong` là tham số **Positional-Only** (bắt buộc truyền theo vị trí trước `/`).
2. `chiet_khau_phan_tram` và `thue_vat` là tham số **Keyword-Only** (bắt buộc đặt tên sau `*`).
3. Công thức: `thanh_tien = (gia_goc * so_luong) * (1 - chiet_khau_phan_tram / 100) * (1 + thue_vat)`.
4. Làm tròn kết quả 2 chữ số thập phân.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def tinh_hoa_don(
    gia_goc: float,
    so_luong: int,
    /,
    *,
    chiet_khau_phan_tram: float = 0.0,
    thue_vat: float = 0.08
) -> float:
    tien_hang = gia_goc * so_luong
    sau_chiet_khau = tien_hang * (1 - chiet_khau_phan_tram / 100)
    tong_cong = sau_chiet_khau * (1 + thue_vat)
    return round(tong_cong, 2)

# Gọi hàm chuẩn:
# 2 tham số đầu truyền theo vị trí, các tham số sau bắt buộc ghi rõ tên
kq = tinh_hoa_don(100_000, 2, chiet_khau_phan_tram=10, thue_vat=0.08)
print("Tổng hóa đơn thanh toán:", kq) # Output: 194400.0
```
</details>

---

### 📝 Bài tập 2: Khắc phục triệt để bẫy Mutable Default Argument
Cho hàm bị lỗi sau:
```python
def them_ghi_chu(noi_dung: str, danh_sach_ghi_chu: list[str] = []) -> list[str]:
    danh_sach_ghi_chu.append(noi_dung)
    return danh_sach_ghi_chu
```
Hãy viết lại hàm này với quy chuẩn chuyên nghiệp (dùng `None` làm giá trị mặc định) để các lần gọi hàm không bị dính chùm dữ liệu của nhau.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
def them_ghi_chu(
    noi_dung: str,
    danh_sach_ghi_chu: list[str] | None = None
) -> list[str]:
    if danh_sach_ghi_chu is None:
        danh_sach_ghi_chu = []  # Tạo list mới độc lập cho mỗi lần gọi
    danh_sach_ghi_chu.append(noi_dung)
    return danh_sach_ghi_chu

# Thử nghiệm 2 lần gọi riêng biệt:
lan_1 = them_ghi_chu("Học Python")
lan_2 = them_ghi_chu("Làm bài tập")

print("Lần 1:", lan_1)  # ['Học Python']
print("Lần 2:", lan_2)  # ['Làm bài tập'] (Đã độc lập hoàn toàn!)
```
</details>

---

### 📝 Bài tập 3: Kết hợp `TypedDict`, `Literal` và `Callable`
1. Định nghĩa một `TypedDict` tên `DonHang` gồm 3 trường: `ma_don: str`, `tong_tien: float`, `trang_thai: Literal["MOI", "DA_THANH_TOAN", "HUY"]`.
2. Viết hàm `xu_ly_don_hang(don: DonHang, bo_tinh_phi: Callable[[float], float]) -> float` để tính tổng số tiền khách cần trả sau khi cộng thêm phí do hàm `bo_tinh_phi` tính ra.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
from collections.abc import Callable
from typing import Literal, TypedDict

class DonHang(TypedDict):
    ma_don: str
    tong_tien: float
    trang_thai: Literal["MOI", "DA_THANH_TOAN", "HUY"]

def xu_ly_don_hang(
    don: DonHang,
    bo_tinh_phi: Callable[[float], float]
) -> float:
    phi_dich_vu = bo_tinh_phi(don["tong_tien"])
    return round(don["tong_tien"] + phi_dich_vu, 2)

don_1: DonHang = {
    "ma_don": "DH-101",
    "tong_tien": 500_000.0,
    "trang_thai": "MOI",
}
tong_tra = xu_ly_don_hang(don_1, lambda tien: tien * 0.02)
print("Tổng tiền phải trả:", tong_tra)  # 510000.0
```
</details>


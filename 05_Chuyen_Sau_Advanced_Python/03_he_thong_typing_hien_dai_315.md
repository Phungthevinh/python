# 📘 BÀI 03: HỆ THỐNG GÕ TĨNH (TYPING) HIỆN ĐẠI CHUẨN PYTHON 3.15

---

## 🎯 Góc Nhìn Người Học: Bản Thiết Kế Kiến Trúc Và Đèn Báo Lỗi

Khi viết một đoạn code ngắn 10 dòng, kiểu động của Python giúp bạn di chuyển cực nhanh. Nhưng khi bước vào các dự án lớn 50,000 dòng trong doanh nghiệp:
- **Không có Type Hints**: Giống như bạn đi vào một căn phòng tối mù mịt. Một lỗi gõ nhầm tên biến hay truyền nhầm số thành chuỗi cũng phải chờ đến lúc chạy thật (Run-time) lúc 2 giờ sáng mới phát nổ!
- **Có Type Hints**: Giống như việc bật đèn sáng rực. Trình soạn thảo (VS Code) và công cụ phân tích tĩnh (`mypy`, `pyright`) sẽ soi lỗi ngay dưới ngón tay bạn đang gõ phím.

> [!NOTE]
> **Quan trọng cần nhớ**: Type hints trong Python là **chú thích hỗ trợ (Type Annotations)** chứ Python runtime mặc định không ép buộc kiểu dữ liệu. Truyền sai kiểu code vẫn có thể chạy, trừ khi bạn dùng các công cụ kiểm tra tĩnh (`mypy`) hoặc thư viện validation như `pydantic`.

---

## 1. Cú Pháp Gõ Tĩnh Hiện Đại (Từ Python 3.10 Đến 3.15)

| Cú pháp cũ (Python 3.8-) | Cú pháp hiện đại (Python 3.10+) | Ý nghĩa & Ứng dụng |
| :--- | :--- | :--- |
| `Union[int, str]` | `int | str` | Có thể là số nguyên HOẶC chuỗi ký tự |
| `Optional[str]` | `str | None` | Có thể là chuỗi hoặc không có gì (`None`) |
| `List[int]`, `Dict[str, int]` | `list[int]`, `dict[str, int]` | Sử dụng trực tiếp kiểu built-in, không cần import |
| `Tuple[int, ...]` | `tuple[int, ...]` | Tuple có độ dài tùy ý chứa toàn số nguyên |
| `typing.TypeVar('T')` | `class Box[T]:` | Generic PEP 695 mới từ Python 3.12+ |

---

## 2. Cuộc Cách Mạng Generics Chuẩn PEP 695 (Python 3.12 - 3.15)

Trước Python 3.12, việc viết một lớp hoặc hàm Generic rất rườm rà. Bạn phải tạo biến kiểu bằng `TypeVar`:

```python
# CÁCH CŨ (RƯỜM RÀ TRƯỚC 3.12):
from typing import TypeVar, Generic
T = TypeVar('T')

class NganXepCu(Generic[T]):
    ...
```

Từ Python 3.12 và chuẩn hóa trên 3.15, cú pháp trở nên thanh thoát:

```python
# CÁCH MỚI PEP 695 (HIỆN ĐẠI 3.12 - 3.15+):
type MaTran[T] = list[list[T]] # Từ khóa `type` hoàn toàn mới

class NganXep[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def day_vao(self, item: T) -> None:
        self._items.append(item)

    def lay_ra(self) -> T:
        return self._items.pop()
```

---

## 3. Structural Subtyping Với `Protocol` (Duck Typing Chuẩn Hoá)

Python nổi tiếng với triết lý **Duck Typing**: *"Nếu nó biết bơi và kêu cạp cạp như một con vịt, thì nó là con vịt"*.

Thay vì ép buộc các class phải kế thừa từ một lớp cha chung (Nominal Subtyping - ABC):
```mermaid
flowchart TD
    subgraph Nominal ["Kế thừa truyền thống (ABC)"]
    Animal["Lớp cha trừu tượng (ABC)"] --> Dog["Chó (Kế thừa Animal)"]
    Animal --> Cat["Mèo (Kế thừa Animal)"]
    end
    subgraph Structural ["Kiểm tra cấu trúc (Protocol)"]
    Duck["Con Vịt (có bơi, kêu)"] -.-> Pro["Protocol: BiếtBơi & BiếtKêu"]
    RobotDuck["Vịt Robot (có bơi, kêu)"] -.-> Pro
    end
```

Với **`Protocol`**, chỉ cần class có đủ các phương thức được yêu cầu là tự động thỏa mãn kiểu dữ liệu, không cần kế thừa cha con:

```python
from typing import Protocol

class CoDienTich(Protocol):
    def tinh_dien_tich(self) -> float: ...

class HinhTron:
    def __init__(self, r: float): self.r = r
    def tinh_dien_tich(self) -> float: return 3.14 * self.r ** 2

class HinhVuong:
    def __init__(self, a: float): self.a = a
    def tinh_dien_tich(self) -> float: return self.a ** 2

# Cả HinhTron và HinhVuong đều hợp lệ cho hàm này mà không cần chung lớp cha!
def in_dt(hinh: CoDienTich) -> None:
    print(hinh.tinh_dien_tich())
```

---

## 4. Deferred Evaluation & Module `annotationlib` (PEP 649 / PEP 749)

Trong các phiên bản Python cũ, khi bạn import một module, Python lập tức đánh giá toàn bộ các chú thích kiểu. Điều này gây tốn RAM và làm chậm quá trình khởi động máy chủ (Cold start).

Từ Python 3.14 và 3.15:
- Python áp dụng **Đánh giá hoãn lại (Deferred Evaluation)** cho chú thích kiểu.
- Bổ sung module chuẩn **`annotationlib`** cho phép lập trình viên đọc chú thích theo 3 định dạng:
  - `annotationlib.Format.VALUE`: Đánh giá ra lớp kiểu dữ liệu thực tế.
  - `annotationlib.Format.FORWARDREF`: Trả về đối tượng ForwardRef nếu chưa import.
  - `annotationlib.Format.SOURCE`: Trả về chuỗi mã nguồn thô của annotation.

```python
import annotationlib

def tinh_toan(x: int) -> str:
    return str(x)

# Lấy annotations một cách an toàn và tối ưu:
ann = annotationlib.get_annotations(tinh_toan, format=annotationlib.Format.VALUE)
print(ann) # {'x': <class 'int'>, 'return': <class 'str'>}
```

---

## 5. Cạm Bẫy Phổ Biến & Cách Phòng Tránh

### ⚠️ Bẫy 1: Nghĩ rằng Type Hints sẽ tự ép kiểu lúc runtime
```python
def nhan_doi(x: int) -> int:
    return x * 2

nhan_doi("abc")  # VẪN CHẠY ĐƯỢC và trả về 'abcabc'! Không hề báo TypeError!
```
- **Khắc phục**: Type hints là dành cho linter (`mypy`) và IDE. Nếu muốn ép kiểu lúc chạy trong các ứng dụng web/API, hãy sử dụng **Pydantic**!

### ⚠️ Bẫy 2: Dùng `type = ...` làm tên biến
Trong Python 3.12+, `type` là một soft-keyword để khai báo kiểu dữ liệu mới (`type DiemSo = float`). Đừng đặt tên biến là `type`, hãy dùng `loai` hoặc `kieu_du_lieu`.

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Xây dựng Cache Generic với PEP 695
Tạo một lớp Generic tên là `BoNhoDem[K, V]` chuẩn PEP 695 có 2 phương thức:
- `luu(khoa: K, gia_tri: V) -> None`
- `lay(khoa: K) -> V | None`

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
class BoNhoDem[K, V]:
    def __init__(self) -> None:
        self._kho: dict[K, V] = {}

    def luu(self, khoa: K, gia_tri: V) -> None:
        self._kho[khoa] = gia_tri

    def lay(self, khoa: K) -> V | None:
        return self._kho.get(khoa, None)

# Thử nghiệm với kiểm tra kiểu chặt chẽ:
cache: BoNhoDem[str, int] = BoNhoDem()
cache.luu("tuoi", 25)
print(cache.lay("tuoi"))  # 25
print(cache.lay("diem"))  # None
```
</details>

---

### 📝 Bài tập 2: Định nghĩa cấu trúc JSON bằng TypedDict
Sử dụng `TypedDict` để định nghĩa kiểu dữ liệu cho một bản ghi người dùng gồm các trường: `id` (int), `email` (str), `la_admin` (bool).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
from typing import TypedDict

class HoSoNguoiDung(TypedDict):
    id: int
    email: str
    la_admin: bool

user: HoSoNguoiDung = {
    "id": 1001,
    "email": "dev@python.org",
    "la_admin": True
}
print(user["email"])
```
</details>

# 📦 BÀI 05: MODULE, PACKAGE VÀ BÍ MẬT CƠ CHẾ IMPORT TRONG PYTHON

> **Góc nhìn người học**: Bạn hãy tưởng tượng mã nguồn của bạn giống như **một xưởng đồ gia dụng**. Ban đầu xưởng nhỏ, bạn để chung búa, đinh, cưa vào một chiếc bàn lớn (1 file `main.py`). Nhưng khi xưởng lớn lên, bạn cần đóng các ngăn tủ chuyên biệt: ngăn chứa dụng cụ đo đạc (Module `toan_hoc.py`), ngăn chứa đồ nghề mộc (Package `go/`). Và quan trọng nhất: khi bạn lấy chiếc máy cưa ra để bảo trì (chạy độc lập), nó sẽ có chế độ tự kiểm tra máy; nhưng khi bạn gắn nó vào dây chuyền sản xuất lớn (import), nó chỉ lặng lẽ làm việc chứ không được tự ý hú còi! Đó chính là ý nghĩa của `if __name__ == '__main__':`!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Tổ Chức Module/Package?

Trong các bài tập vỡ lòng, ta thường gom tất cả mã nguồn vào một tệp tin duy nhất. Nhưng trong một dự án thực tế:
- Tệp tin dài hàng ngàn dòng code sẽ trở thành "ác mộng" bảo trì.
- Nhiều lập trình viên cùng làm việc trên 1 tệp tin sẽ liên tục bị xung đột mã nguồn (Git merge conflicts).
- Bạn không thể tái sử dụng lại các hàm tiện ích đã viết cho các dự án sau.

Python giải quyết bài toán này bằng hai khái niệm cực kỳ trực quan:
1. **Module**: Đơn giản là một tệp tin Python kết thúc bằng đuôi `.py`.
2. **Package**: Là một thư mục chứa nhiều module con bên trong. Thư mục này thường chứa một tệp đặc biệt tên là `__init__.py` để đóng vai trò "lễ tân / bộ khởi tạo" của cả gói.

---

## 2. Bảng Cú Pháp & Các Kiểu Lệnh Import

| Cú pháp import | Ý nghĩa hoạt động | Đánh giá & Khuyên dùng |
| :--- | :--- | :--- |
| `import math` | Nạp toàn bộ module `math` vào không gian tên riêng | ✅ **Rất tốt**: Gọi hàm rõ ràng qua `math.sqrt()` |
| `from math import sqrt, pi` | Nạp trực tiếp hàm `sqrt` và hằng số `pi` vào file hiện tại | ✅ **Tốt**: Gọi ngắn gọn `sqrt(16)`, không cần tiền tố |
| `import pandas as pd` | Nạp module và đổi tên đại diện (Alias) | ✅ **Rất tốt**: Chuẩn mực cho các thư viện dài |
| `from math import *` | Nạp bừa bãi tất cả mọi thứ có trong module | ❌ **Cực kỳ nguy hiểm**: Làm ô nhiễm namespace, dễ đè mất biến cũ |
| `if __name__ == '__main__':` | Khối lệnh chỉ chạy khi tệp này được người dùng kích hoạt trực tiếp | 🌟 **Bắt buộc**: Ngăn code chạy tự do khi bị tệp khác import |
| `__all__ = ['ham_a', 'LopB']` | Danh sách quy định các hàm/lớp được phép nạp khi ai đó dùng `import *` | ✅ Nên có trong tệp `__init__.py` của package |
| `sys.path` | Danh sách các thư mục mà Python sẽ tìm kiếm khi gặp lệnh `import` | Hiểu cơ chế để xử lý lỗi `ModuleNotFoundError` |
| `lazy import json` | Nạp hoãn lại (PEP 810 - **Python 3.15+**): chỉ tải module khi thực sự chạm tới | 🚀 **Rất tốt**: Tăng tốc khởi động cho CLI & ứng dụng lớn |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm trong tệp `05_module_package_va_import.py`.

### 3.1. Bí mật đằng sau biến `__name__`
Mỗi khi Python khởi chạy một tệp tin, nó tự động gán một biến đặc biệt tên là `__name__`:
- Nếu tệp đó là **tệp mở đầu** được chạy bằng lệnh `python file.py` ➔ Python gán giá trị `__name__ = "__main__"`.
- Nếu tệp đó được **import từ một tệp khác** ➔ Python gán giá trị `__name__ = "ten_file"`.

```python
# Tệp tien_ich.py
def chao_mung():
    print("Xin chào bạn!")

# Khối này chỉ chạy khi lập trình viên test riêng file tien_ich.py
if __name__ == "__main__":
    print("Đang chạy thử nghiệm riêng file tien_ich...")
    chao_mung()
```
Khi bạn ở tệp `main.py` và gõ `import tien_ich`, đoạn lệnh test trong `if __name__ == "__main__":` sẽ hoàn toàn bị bỏ qua, không làm phiền chương trình chính!

### 3.2. Giải Mã Chi Tiết Tệp `__init__.py` — Trái Tim Của Package

Rất nhiều người mới học Python thấy tệp `__init__.py` thường bị để trống nên nghĩ rằng nó "vô dụng". Thực tế, `__init__.py` là **điểm nhập cảnh (entry point)** và là **bộ mặt giao tiếp** của cả một package.

#### a) `__init__.py` là gì và khi nào nó chạy?
- Khi bạn `import my_pkg` **hoặc** thậm chí chỉ import một module con `from my_pkg import utils`, Python sẽ **tự động tìm và chạy tệp `my_pkg/__init__.py` đầu tiên** trước khi nạp bất kỳ module con nào bên trong.
- Giống như mọi module khác, `__init__.py` chỉ chạy **đúng 1 lần duy nhất** trong suốt vòng đời chương trình, sau đó kết quả được lưu vào bộ nhớ đệm `sys.modules`. Những lần `import` sau sẽ lấy ngay từ cache.

#### b) Regular Package (có `__init__.py`) vs. Namespace Package (không có `__init__.py`)
Từ Python 3.3+ (PEP 420), Python cho phép một thư mục không có `__init__.py` vẫn có thể import được gọi là **Namespace Package**. Tuy nhiên trong thực tế, hầu hết dự án vẫn **nên tạo `__init__.py`**:

| Tiêu chí | Regular Package (có `__init__.py`) | Namespace Package (không có `__init__.py` - PEP 420) |
| :--- | :--- | :--- |
| **Cách nhận diện** | Thư mục chứa tệp `__init__.py` | Thư mục chỉ chứa các `.py` hoặc thư mục con |
| **Khởi tạo & Public API** | Có thể gom hàm, đặt `__version__`, `__all__`, thiết lập logger | Không có file chạy khởi tạo; không định nghĩa được API ở cấp thư mục |
| **Gộp nhiều thư mục** | Không (mỗi package nằm ở 1 nơi) | Có thể rải các phần của cùng 1 package ở nhiều đường dẫn khác nhau (plugin system) |
| **Tương thích công cụ** | Chuẩn mực cho `pytest`, `mypy`, công cụ đóng gói (`hatchling`, `setuptools`) | Một số công cụ kiểm thử / quét package cũ có thể bỏ qua nếu thiếu `__init__.py` |

#### c) 5 Cách Sử Dụng `__init__.py` Chuẩn Công Nghiệp

1. **Cách 1: Để trống hoàn toàn (Empty file)**
   Dùng khi bạn chỉ muốn đánh dấu thư mục là một Regular Package (ví dụ `tests/__init__.py` hoặc các package con chỉ để phân nhóm file) mà chưa cần xuất gì ra ngoài.

2. **Cách 2: Gom và xuất Public API (Facade Pattern / Re-export)**
   Giấu cấu trúc file phức tạp bên trong, giúp người dùng bên ngoài gọi ngắn gọn thay vì phải nhớ đường dẫn sâu:
   ```python
   # File: kho_tien_ich/__init__.py
   # Dùng dấu chấm (.) để import tương đối từ các module anh em cùng thư mục
   from .toan_hoc import cong, nhan
   from .chuoi import chuan_hoa_ten
   ```
   Nhờ vậy, bên ngoài chỉ cần viết `from kho_tien_ich import cong` thay vì phải viết dài dòng `from kho_tien_ich.toan_hoc import cong`.

3. **Cách 3: Kiểm soát `from pkg import *` bằng `__all__`**
   ```python
   # File: kho_tien_ich/__init__.py
   from .toan_hoc import cong, nhan, _ham_noi_bo

   # Chỉ cho phép xuất 2 hàm công khai khi ai đó dùng `import *`
   __all__ = ["cong", "nhan", "__version__"]
   ```
   Nếu không có `__all__`, lệnh `from kho_tien_ich import *` có thể kéo theo cả biến tạm, module phụ hoặc hàm nội bộ làm ô nhiễm namespace.

4. **Cách 4: Khai báo Metadata & Khởi tạo nhẹ cấp Package**
   Thường dùng để đặt thông tin phiên bản hoặc cấu hình logger mặc định cho thư viện:
   ```python
   # File: kho_tien_ich/__init__.py
   import logging

   __version__ = "1.0.0"
   __author__ = "Team Python"

   # Gắn NullHandler để thư viện không tự ý in log rác nếu app chính chưa cấu hình logging
   logging.getLogger(__name__).addHandler(logging.NullHandler())
   ```
   > [!WARNING]
   > Chỉ đặt các thiết lập **nhẹ** trong `__init__.py`. Tuyệt đối tránh mở kết nối Database, đọc file nặng, gọi API mạng hoặc `print()` trực tiếp trong `__init__.py` vì mọi lệnh `import` chạm tới package đều sẽ bị chậm theo!

5. **Cách 5 (Nâng cao): Lazy Loading thuộc tính nặng với `__getattr__` (PEP 562)**
   Khi package có hàng chục module nặng (ví dụ thư viện AI/Data), bạn có thể giữ `from my_pkg import HeavyModel` tiện lợi nhưng chỉ thực sự nạp `HeavyModel` khi người dùng gọi tới nó:
   ```python
   # File: kho_tien_ich/__init__.py
   def __getattr__(name: str):
       if name == "PI_CHINH_XAC":
           from . import nang_cao  # Chỉ nạp module nang_cao.py khi PI_CHINH_XAC được truy cập
           return nang_cao.PI_CHINH_XAC
       raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
   ```

#### d) Quy Tắc Import Tương Đối (Relative Import) Trong Package
Bên trong `__init__.py` và các module con của một package, ta thường dùng dấu chấm (`.`) để chỉ vị trí tương đối:
- `from . import toan_hoc`: Nạp module `toan_hoc.py` **cùng cấp** thư mục hiện tại.
- `from .toan_hoc import cong`: Lấy hàm `cong` từ module anh em `toan_hoc.py`.
- `from ..core.config import SETTINGS`: Đi ngược lên **1 cấp thư mục cha** (`..`) rồi vào `core/config.py`.

> [!IMPORTANT]
> **Relative Import chỉ hoạt động khi file được nạp như một phần của package** (ví dụ chạy từ thư mục gốc bằng `python -m kho_tien_ich.toan_hoc`). Nếu bạn chạy trực tiếp `python kho_tien_ich/toan_hoc.py`, Python sẽ báo lỗi `ImportError: attempted relative import with no known parent package` vì không xác định được package cha!

### 3.3. Cơ chế tìm kiếm của Python qua `sys.path`
Khi bạn gõ lệnh `import abc_xyz`, Python sẽ lần lượt lùng sục theo thứ tự:
1. Thư mục chứa chính tệp tin đang chạy.
2. Các đường dẫn trong biến môi trường `PYTHONPATH`.
3. Thư mục thư viện chuẩn (Standard Library) của Python cài trên máy.
4. Thư mục `site-packages` (nơi chứa các thư viện cài qua `pip`).

Nếu tìm hết danh sách `sys.path` mà không thấy, Python sẽ ném ra lỗi: `ModuleNotFoundError: No module named 'abc_xyz'`.

### 3.4. Explicit Lazy Imports (PEP 810 - Tính Năng Chủ Lực Python 3.15)
Trước Python 3.15, nếu bạn đặt `import` ở đầu file cho nhiều thư viện nặng (như `pandas`, `numpy`, `matplotlib`), chương trình CLI sẽ khởi động chậm dù người dùng chỉ chạy lệnh `--help`. Từ **Python 3.15**, từ khóa mềm `lazy` cho phép giữ lệnh import gọn gàng ở đầu file theo PEP 8 nhưng **chỉ thực sự nạp module vào RAM tại thời điểm đầu tiên biến được sử dụng**:

```python
lazy import statistics
lazy from math import sqrt

# Ở đây `statistics` và `math` CHƯA được thực sự nạp!
# Chỉ khi dòng dưới chạy, Python mới tải module:
print(sqrt(16))  # 4.0
```
> [!NOTE]
> Theo **PEP 810**, `lazy import` chỉ được đặt ở **cấp độ module (top-level)**, không được viết bên trong thân hàm (`SyntaxError: lazy import not allowed inside functions`) hay khối `try/except`.

### 3.5. Kết quả hiển thị khi chạy `python 05_module_package_va_import.py`:
```text
[PHẦN 1: BÍ MẬT BIẾN __name__]
Giá trị hiện tại của __name__ trong tệp này là: '__main__'
-> Tệp này đang được CHẠY TRỰC TIẾP từ dòng lệnh!

[PHẦN 2: THỰC NGHIỆM __init__.py VÀ IMPORT PACKAGE]
  [__init__.py] Đang khởi tạo package kho_tien_ich (chỉ chạy 1 lần!)
Import thành công từ package: kho_tien_ich | version: 1.0.0
Kết quả cong(10, 5) = 15
Kết quả nhan(10, 5) = 50
Danh sách public export (__all__): ['cong', 'nhan', '__version__']
Trước khi gọi PI_CHINH_XAC, 'kho_tien_ich.nang_cao' đã nạp? False
Truy cập lazy qua __getattr__: 3.1415926535
Sau khi gọi PI_CHINH_XAC, 'kho_tien_ich.nang_cao' đã nạp? True

[PHẦN 3: BẪY CIRCULAR IMPORT & CÁCH GIẢI QUYẾT]
  => Lỗi: ImportError: cannot import name ... from partially initialized module

[PHẦN 4: EXPLICIT LAZY IMPORTS (PEP 810 - PYTHON 3.15)]
  * Trước khi truy cập, 'fractions' đã nạp trong sys.modules? False
  * Sau khi dùng fractions.Fraction(3, 4) = 3/4 | đã nạp? True
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Đặt tên file trùng với thư viện chuẩn của Python
```text
Thư mục dự án của bạn:
  ├── math.py      <-- Bạn tự đặt tên file mình là math.py!
  └── main.py      <-- Trong này bạn gõ: import math
```
Khi `main.py` chạy, Python tìm thấy ngay file `math.py` cùng thư mục của bạn thay vì nạp thư viện `math` chuẩn của hệ thống! Hậu quả là hàm `math.sqrt()` biến mất và chương trình sập!
- **Khắc phục**: Tuyệt đối không đặt tên file trùng với các từ khóa hoặc thư viện chuẩn như: `math.py`, `random.py`, `json.py`, `email.py`, `test.py`...

### ⚠️ Bẫy 2: Circular Import (Nhập vòng tròn con rắn tự cắn đuôi)
Xảy ra khi file A nạp file B, và trong file B lại nạp ngược file A:
```python
# File nguoi_dung.py
from don_hang import DonHang # Chờ don_hang nạp xong...

# File don_hang.py
from nguoi_dung import NguoiDung # Chờ nguoi_dung nạp xong...
```
- **Hậu quả**: `ImportError: cannot import name ... from partially initialized module`
- **Cách khắc phục**:
  1. Đưa lệnh import vào bên trong thân hàm (Local import) chỉ khi nào hàm được gọi mới nạp.
  2. Tách phần dùng chung ra một file thứ 3 (ví dụ `models.py` hoặc `common.py`).

### ⚠️ Bẫy 3: Lạm dụng `__init__.py` hoặc chạy nhầm file dùng Relative Import
1. **Nhồi code nặng vào `__init__.py`**: Nhiều người viết code kết nối Database hoặc nạp model AI ngay trong `__init__.py`. Hệ quả là dù ở chỗ khác bạn chỉ muốn `from my_pkg.utils import format_date` (một hàm rất nhẹ), Python vẫn phải chạy `my_pkg/__init__.py` trước làm cả chương trình bị đơ hoặc kéo theo lỗi Circular Import.
2. **Chạy trực tiếp file con có dấu chấm (`from . import ...`)**: Gõ `python my_pkg/sub.py` sẽ chết ngay với lỗi `ImportError: attempted relative import with no known parent package`.
   - **Khắc phục**: Chạy từ thư mục gốc bằng cờ `-m`: `python -m my_pkg.sub`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Cấu trúc hóa một gói tính toán hình học
Hãy mô tả cách tổ chức cây thư mục cho một package tên là `hinh_hoc` gồm 2 module con: `hinh_vuong.py` (tính diện tích, chu vi hình vuông) và `hinh_tron.py` (tính diện tích, chu vi hình tròn). Viết nội dung tệp `__init__.py` sao cho người dùng có thể viết `from hinh_hoc import tinh_dt_tron`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

**Cấu trúc thư mục:**
```text
du_an/
  ├── hinh_hoc/
  │     ├── __init__.py
  │     ├── hinh_vuong.py
  │     └── hinh_tron.py
  └── main.py
```

**Nội dung `hinh_hoc/hinh_tron.py`:**
```python
import math

def tinh_dt_tron(ban_kinh: float) -> float:
    return math.pi * ban_kinh ** 2
```

**Nội dung `hinh_hoc/__init__.py`:**
```python
from .hinh_tron import tinh_dt_tron
from .hinh_vuong import tinh_dt_vuong

__all__ = ["tinh_dt_tron", "tinh_dt_vuong"]
```

**Sử dụng tại `main.py`:**
```python
from hinh_hoc import tinh_dt_tron
print("Diện tích hình tròn r=5:", tinh_dt_tron(5))
```
</details>

---

### 📝 Bài tập 2: Thêm đường dẫn thư mục cha vào `sys.path`
Giả sử bạn đang chạy một script kiểm thử nằm trong thư mục con `tests/test_api.py`, làm cách nào để script này có thể import được module `ung_dung.py` nằm ở thư mục gốc cha của dự án?

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import sys
from pathlib import Path

# Lấy đường dẫn thư mục cha (gốc dự án)
thu_muc_hien_tai = Path(__file__).resolve().parent # thư mục tests/
thu_muc_goc = thu_muc_hien_tai.parent              # thư mục cha dự án

# Thêm vào đầu danh sách tìm kiếm của Python
sys.path.insert(0, str(thu_muc_goc))

# Giờ đây đã có thể import bình thường!
import ung_dung
print("Import thành công ứng dụng từ thư mục gốc!")
```
</details>

---

### 📝 Bài tập 3: Gỡ rối Circular Import bằng Local Import
Cho hai mô-đun bị lỗi import vòng tròn sau:
- Module `tac_gia.py`: muốn có hàm `in_sach(tg)` lấy danh sách từ `sach.py`.
- Module `sach.py`: muốn có hàm `in_tac_gia(s)` lấy thông tin từ `tac_gia.py`.
Hãy viết giải pháp sử dụng Local Import để giải quyết triệt để lỗi này.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

**Giải pháp Local Import (Đưa lệnh import vào trong thân hàm):**

```python
# File tac_gia.py
class TacGia:
    def __init__(self, ten: str):
        self.ten = ten

    def lay_danh_sach_sach(self):
        # Không import ở đầu file, chỉ import khi hàm được thực thi
        from sach import tim_sach_theo_tac_gia
        return tim_sach_theo_tac_gia(self.ten)

# File sach.py
class Sach:
    def __init__(self, tieu_de: str, tac_gia: str):
        self.tieu_de = tieu_de
        self.tac_gia = tac_gia

def tim_sach_theo_tac_gia(ten_tac_gia: str):
    return [f"Sách lập trình của {ten_tac_gia}"]
```
Khi đưa lệnh import vào trong thân hàm (Local Import), cả hai file đều hoàn tất quá trình định nghĩa module mà không bị chặn lại giữa chừng!
</details>


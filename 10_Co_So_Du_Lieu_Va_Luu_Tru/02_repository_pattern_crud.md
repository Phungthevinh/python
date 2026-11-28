# 📘 BÀI 02: MẪU THIẾT KẾ REPOSITORY PATTERN VÀ THAO TÁC CRUD

---

## 💡 1. Mẫu Thiết Kế Repository Là Gì? (Hình Ảnh Người Phục Vụ Bàn)

Khi viết các ứng dụng lớn, nếu bạn đặt các câu lệnh SQL `SELECT * FROM ...` rải rác ở khắp mọi nơi trong code giao diện hay xử lý nghiệp vụ, ứng dụng sẽ trở thành một "nồi lẩu thập cẩm" rất khó bảo trì. Bạn cần **Mẫu thiết kế Repository (Repository Pattern)**:

> 🧠 **Ẩn dụ đời thực:** Hãy tưởng tượng bạn đi ăn tại một nhà hàng sang trọng:
> - **Bạn (Khách hàng)**: Đại diện cho **Tầng Nghiệp vụ (Business Logic)**.
> - **Nhà bếp & Kho đông lạnh**: Đại diện cho **Cơ sở dữ liệu (SQLite, Postgres, MySQL)**.
> - **Người phục vụ bàn**: Đại diện cho **Repository**.
>
> Bạn không tự tiện chạy xộc vào nhà bếp lấy thịt bò, bật bếp ga nấu nướng. Bạn chỉ cần gọi người phục vụ: *"Cho tôi 1 phần bít tết!"* (`repo.lay_mon("bit_tet")`). Người phục vụ sẽ tự vào bếp, lấy nguyên liệu, chế biến và bưng đĩa thức ăn thành phẩm ra bàn cho bạn.
>
> **Lợi ích lớn nhất:** Sau này nhà hàng có đổi từ bếp ga sang bếp điện, hay chuyển nguồn nhập thịt từ Úc sang Mỹ (đổi từ SQLite sang PostgreSQL), **bạn (tầng nghiệp vụ) hoàn toàn không cần bận tâm hay thay đổi cách gọi món**!

---

## 🛠️ 2. Bốn Thao Tác CRUD Cơ Bản & Hợp Đồng Protocol

Mọi hệ thống quản lý dữ liệu trên thế giới (từ Facebook, Shopee, ngân hàng đến app quản lý sinh viên) đều xoay quanh 4 thao tác nền tảng gọi tắt là **CRUD**:

| Chữ cái | Thao tác | Tên tiếng Anh | Phương thức trong Repo | Câu lệnh SQL |
| :---: | :--- | :--- | :--- | :---: |
| **C** | **Tạo mới** | **C**reate | `repo.them(entity)` | `INSERT INTO ...` |
| **R** | **Đọc / Tra cứu** | **R**ead | `repo.tim_theo_id(id)` / `repo.lay_tat_ca()` | `SELECT ...` |
| **U** | **Cập nhật** | **U**pdate | `repo.cap_nhat_gia(id, gia_moi)` | `UPDATE ...` |
| **D** | **Xóa bỏ** | **D**elete | `repo.xoa(id)` | `DELETE FROM ...` |

Trong Python 3.12+, ta sử dụng `typing.Protocol` để định nghĩa một hợp đồng giao tiếp trừu tượng (Abstract Interface) mà không cần phụ thuộc vào bất kỳ thư viện CSDL cụ thể nào!

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn triển khai hoàn chỉnh trong file [02_repository_pattern_crud.py](02_repository_pattern_crud.py):

```python
from contextlib import closing
import sqlite3
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class SanPhamEntity:
    id: int | None
    ten: str
    gia: float
    so_luong: int


class ISanPhamRepository(Protocol):
    """Giao thức trừu tượng định nghĩa hợp đồng lưu trữ."""
    def them(self, sp: SanPhamEntity) -> SanPhamEntity: ...
    def tim_theo_id(self, sp_id: int) -> SanPhamEntity | None: ...
    def cap_nhat_gia(self, sp_id: int, gia_moi: float) -> bool: ...
    def xoa(self, sp_id: int) -> bool: ...
    def lay_tat_ca(self) -> list[SanPhamEntity]: ...


class SQLiteSanPhamRepository:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS san_pham (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ten TEXT NOT NULL,
                    gia REAL NOT NULL,
                    so_luong INTEGER NOT NULL
                )
            """)

    def them(self, sp: SanPhamEntity) -> SanPhamEntity:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO san_pham (ten, gia, so_luong) VALUES (?, ?, ?)",
                (sp.ten, sp.gia, sp.so_luong)
            )
            sp.id = cursor.lastrowid
            return sp

    def tim_theo_id(self, sp_id: int) -> SanPhamEntity | None:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM san_pham WHERE id = ?", (sp_id,))
            row = cursor.fetchone()
            if row:
                return SanPhamEntity(id=row["id"], ten=row["ten"], gia=row["gia"], so_luong=row["so_luong"])
            return None

    def cap_nhat_gia(self, sp_id: int, gia_moi: float) -> bool:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE san_pham SET gia = ? WHERE id = ?", (gia_moi, sp_id))
            return cursor.rowcount > 0

    def xoa(self, sp_id: int) -> bool:
        with closing(sqlite3.connect(self.db_path)) as conn, conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM san_pham WHERE id = ?", (sp_id,))
            return cursor.rowcount > 0

    def lay_tat_ca(self) -> list[SanPhamEntity]:
        with closing(sqlite3.connect(self.db_path)) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM san_pham")
            return [
                SanPhamEntity(id=r["id"], ten=r["ten"], gia=r["gia"], so_luong=r["so_luong"])
                for r in cursor.fetchall()
            ]
```

### Chạy file thực thi:
```bash
python 10_Co_So_Du_Lieu_Va_Luu_Tru/02_repository_pattern_crud.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 10_02: REPOSITORY DESIGN PATTERN VÀ THAO TÁC CRUD
======================================================================

--- 1. TẠO MỚI (CREATE) QUA REPOSITORY ---
--- INPUT ---: Thêm 2 thực thể sản phẩm vào cơ sở dữ liệu
--- OUTPUT ---:
  * Đã lưu sp_a với id=1: SanPhamEntity(id=1, ten='Màn hình Dell UltraSharp', gia=12000000.0, so_luong=5)
  * Đã lưu sp_b với id=2: SanPhamEntity(id=2, ten='Bàn phím cơ Keychron', gia=2500000.0, so_luong=15)

--- 2. ĐỌC VÀ CẬP NHẬT GIÁ (READ & UPDATE) ---
--- INPUT ---: Cập nhật giá sản phẩm #1 thành 11,500,000 VND
--- OUTPUT ---:
  * Dữ liệu sau cập nhật: SanPhamEntity(id=1, ten='Màn hình Dell UltraSharp', gia=11500000.0, so_luong=5)

--- 3. TRUY VẤN TOÀN BỘ DANH SÁCH (READ ALL) ---
--- OUTPUT ---:
  -> [1] Màn hình Dell UltraSharp     | Giá:   11,500,000 VND | Tồn: 5
  -> [2] Bàn phím cơ Keychron         | Giá:    2,500,000 VND | Tồn: 15

--- 4. XÓA BẢN GHI (DELETE) ---
--- INPUT ---: Xóa sản phẩm #2 khỏi cơ sở dữ liệu
--- OUTPUT ---:
  * Xóa thành công: True
  * Số lượng sản phẩm còn lại: 1

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Để lộ các câu truy vấn SQL ra ngoài tầng Controller / UI
Nếu trong file giao diện bạn viết `cursor.execute("SELECT ...")`, ứng dụng của bạn đã vi phạm nguyên tắc tách biệt trách nhiệm. Khi cơ sở dữ liệu đổi cấu trúc cột hay chuyển hệ quản trị, bạn sẽ phải lục tìm và sửa hàng trăm file giao diện! Luôn gọi qua `repository.tim_theo_id(...)`.

### ⚠️ Bẫy 2: Không kiểm tra `cursor.rowcount` khi Cập nhật hoặc Xóa
Khi bạn chạy câu lệnh `UPDATE san_pham SET gia = 100 WHERE id = 9999` (với id không hề tồn tại), SQLite sẽ không hề báo lỗi ngoại lệ. Nếu hàm của bạn chỉ đơn thuần trả về `True`, hệ thống sẽ tưởng là đã cập nhật thành công!  
**Cách sửa chuẩn:** Luôn kiểm tra `return cursor.rowcount > 0` để biết chắc chắn có ít nhất 1 dòng dữ liệu thực sự bị tác động.

### ⚠️ Bẫy 3: Trả về Tuple thô thay vì Domain Entity
Nếu hàm trả về `(1, "Bàn phím", 2500000.0, 15)`, người gọi code sẽ phải nhớ `row[1]` là tên hay `row[2]` là giá. Khi có ai đó chèn thêm 1 cột mới vào bảng SQL, toàn bộ chỉ số `row[i]` sẽ bị lệch và sinh lỗi ngầm cực kỳ nguy hiểm. Luôn đóng gói vào `@dataclass SanPhamEntity`.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Thêm phương thức tìm sản phẩm theo tên (`tim_theo_ten`)
Hãy bổ sung vào `ISanPhamRepository` và `SQLiteSanPhamRepository` phương thức `tim_theo_ten(self, ten_can_tim: str) -> list[SanPhamEntity]` hỗ trợ tìm kiếm gần đúng (chứa từ khóa, không phân biệt hoa thường).

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
def tim_theo_ten(self, ten_can_tim: str) -> list[SanPhamEntity]:
    with closing(sqlite3.connect(self.db_path)) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        mau = f"%{ten_can_tim}%"
        cursor.execute("SELECT * FROM san_pham WHERE ten LIKE ?", (mau,))
        return [
            SanPhamEntity(id=r["id"], ten=r["ten"], gia=r["gia"], so_luong=r["so_luong"])
            for r in cursor.fetchall()
        ]

# Chạy thử:
repo = SQLiteSanPhamRepository(db_file)
ds = repo.tim_theo_ten("Dell")
print(f"Tìm thấy: {ds}")
```
*Lưu ý:* Trong SQLite mặc định, toán tử `LIKE` chỉ không phân biệt chữ hoa/thường cho ký tự ASCII (`A-Z`); với chữ tiếng Việt có dấu (`Đ`/`đ`, `Ă`/`ă`), cần chuẩn hóa cột tìm kiếm (lưu thêm cột chữ thường/không dấu) hoặc đăng ký hàm Python tùy biến bằng `conn.create_function`.
</details>

---

### 📌 Bài tập 2: Thao tác trừ kho an toàn (`giam_ton_kho`)
Hãy viết phương thức `giam_ton_kho(self, sp_id: int, so_luong_mua: int) -> bool` thực hiện giảm số lượng sản phẩm. Nếu số lượng trong kho không đủ để trừ, hủy thao tác và trả về `False`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
def giam_ton_kho(self, sp_id: int, so_luong_mua: int) -> bool:
    if so_luong_mua <= 0:
        return False
    with closing(sqlite3.connect(self.db_path)) as conn, conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE san_pham SET so_luong = so_luong - ? WHERE id = ? AND so_luong >= ?",
            (so_luong_mua, sp_id, so_luong_mua)
        )
        return cursor.rowcount > 0

# Chạy thử:
# Màn hình Dell có 5 chiếc, khách mua 2 chiếc -> Thành công!
thanh_cong = repo.giam_ton_kho(1, 2)
print(f"Giảm kho thành công: {thanh_cong}")
```
</details>

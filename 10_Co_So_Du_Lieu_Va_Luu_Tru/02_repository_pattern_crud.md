# 📘 BÀI 02: MẪU THIẾT KẾ REPOSITORY PATTERN VÀ THAO TÁC CRUD

---

## 💡 1. Mẫu Thiết Kế Repository Là Gì? (Hình Ảnh Nhân Viên Phục Vụ Bàn)

Hãy tưởng tượng bạn đi ăn nhà hàng:
- Bạn là thực khách (Tầng Nghiệp vụ - Business Logic).
- Bạn không tự tiện chạy thẳng vào kho lạnh lấy thịt bò, bật bếp ga lên nấu (Truy vấn SQL trực tiếp).
- Bạn chỉ cần gọi **Người phục vụ bàn (Repository)**: *"Cho tôi 1 đĩa bít tết!"*.
- Người phục vụ sẽ lo liệu việc vào kho lấy thịt, chế biến và mang ra đĩa cho bạn.

Trong phần mềm:
- **Repository Pattern** đóng vai trò làm người phục vụ. Nó giúp **tách biệt hoàn toàn code xử lý nghiệp vụ ra khỏi các câu lệnh SQL**.
- Sau này nếu bạn đổi từ SQLite sang PostgreSQL hay MySQL, bạn **chỉ cần sửa đúng 1 chỗ trong Repository** mà không làm ảnh hưởng gì đến toàn bộ phần còn lại của ứng dụng!

---

## 🔄 2. Bốn Thao Tác CRUD Cơ Bản Của Mọi Ứng Dụng

| Chữ cái | Tên tiếng Anh | Hành động tương ứng | Câu lệnh SQL |
| :---: | :---: | :--- | :---: |
| **C** | **Create** | Tạo mới một bản ghi | `INSERT` |
| **R** | **Read** | Đọc, tra cứu thông tin | `SELECT` |
| **U** | **Update** | Sửa đổi thông tin đã có | `UPDATE` |
| **D** | **Delete** | Xóa bỏ một bản ghi | `DELETE` |

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_repository_pattern_crud.py
from dataclasses import dataclass

@dataclass
class SanPham:
    id: int
    ten: str
    gia: float


class SanPhamRepository:
    """Kho lưu trữ sản phẩm (Repository)."""
    def __init__(self):
        self._kho = {}

    def them(self, sp: SanPham):
        self._kho[sp.id] = sp

    def tim_theo_id(self, sp_id: int) -> SanPham | None:
        return self._kho.get(sp_id)

    def cap_nhat_gia(self, sp_id: int, gia_moi: float) -> bool:
        if sp_id in self._kho:
            self._kho[sp_id].gia = gia_moi
            return True
        return False


# --- INPUT ---
repo = SanPhamRepository()
repo.them(SanPham(1, "Màn hình 4K", 10_000_000))
repo.them(SanPham(2, "Bàn phím cơ", 2_000_000))

print("--- INPUT ---: Đã thêm 2 sản phẩm vào Repository")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
sp = repo.tim_theo_id(1)
print(f"  * Tìm sản phẩm #1: {sp.ten} - {sp.gia:,.0f} VND")

repo.cap_nhat_gia(1, 9_500_000)
sp_sau_giam = repo.tim_theo_id(1)
print(f"  * Sau khi hạ giá : {sp_sau_giam.ten} - {sp_sau_giam.gia:,.0f} VND")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Đã thêm 2 sản phẩm vào Repository

--- OUTPUT ---:
  * Tìm sản phẩm #1: Màn hình 4K - 10,000,000 VND
  * Sau khi hạ giá : Màn hình 4K - 9,500,000 VND
```


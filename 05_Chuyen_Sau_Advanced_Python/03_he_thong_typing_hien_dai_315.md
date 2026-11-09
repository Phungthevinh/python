# 📘 BÀI 03: HỆ THỐNG GÕ TĨNH (TYPING) HIỆN ĐẠI CHUẨN PYTHON 3.15

---

## 💡 1. Tại Sao Lại Cần Gõ Tĩnh (Type Hints)?

Python là ngôn ngữ kiểu động (Dynamic Typing) - bạn không cần khai báo biến là số hay chữ.  
Điều này giúp viết code rất nhanh, nhưng khi dự án phình to lên 50,000 dòng code, bạn sẽ gặp ác mộng:  
- Bạn không biết hàm này nhận vào danh sách số hay chuỗi chữ?  
- Một lỗi gõ nhầm chữ cái đơn giản cũng phải chờ đến lúc chạy chương trình mới phát hiện ra.

**Hệ thống Gõ tĩnh (Type Hints)** giúp bạn:
1. Trình soạn thảo (VS Code) gợi ý code chuẩn xác 100%.
2. Bắt lỗi ngay trong lúc bạn đang gõ phím mà không cần chạy chương trình!

---

## 🚀 2. Điểm Mới Đột Phá Trong Python 3.12 - 3.15 (PEP 695)

Trước đây (Python 3.8 - 3.11), để viết một hàm dùng chung cho nhiều kiểu dữ liệu (Generic), bạn phải import `TypeVar` rất dài dòng.  
Từ **Python 3.12 và chuẩn hóa trên Python 3.15**, cú pháp đã trở nên thanh thoát và tự nhiên như toán học:

### Cú pháp từ khóa `type`:
```python
# Định nghĩa bí danh kiểu mới cực kỳ ngắn gọn:
type DinhDanh = int | str
type ToaDo = tuple[float, float]
```

### Cú pháp Generic với ngoặc vuông `[T]`:
```python
# T là biến đại diện cho bất kỳ kiểu dữ liệu nào truyền vào:
def lay_phan_tu_dau[T](danh_sach: list[T]) -> T | None:
    return danh_sach[0] if danh_sach else None
```

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 03_he_thong_typing_hien_dai_315.py

# 1. Cấu trúc Ngăn xếp Generic Stack[T] chuẩn PEP 695
class NganXep[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def them(self, item: T) -> None:
        self._items.append(item)

    def lay_ra(self) -> T:
        return self._items.pop()

    def xem_dinh(self) -> T | None:
        return self._items[-1] if self._items else None


# --- INPUT ---
stack_so: NganXep[int] = NganXep()
print("--- INPUT ---: Đẩy các số nguyên 10, 20, 30 vào ngăn xếp")
stack_so.them(10)
stack_so.them(20)
stack_so.them(30)

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
print(f"  * Phần tử trên đỉnh ngăn xếp: {stack_so.xem_dinh()}")
lay = stack_so.lay_ra()
print(f"  * Lấy ra phần tử: {lay}")
print(f"  * Đỉnh mới sau khi lấy: {stack_so.xem_dinh()}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Đẩy các số nguyên 10, 20, 30 vào ngăn xếp

--- OUTPUT ---:
  * Phần tử trên đỉnh ngăn xếp: 30
  * Lấy ra phần tử: 30
  * Đỉnh mới sau khi lấy: 20
```


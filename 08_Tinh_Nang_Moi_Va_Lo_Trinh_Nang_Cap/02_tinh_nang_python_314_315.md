# 📘 BÀI 02: TÍNH NĂNG VÀ CƠ CHẾ NỀN TẢNG PYTHON 3.14 VÀ 3.15

---

## 🎯 Góc Nhìn Người Học: Tối Ưu Tận Cùng Cỗ Máy CPython

Nếu như Python 3.12 và 3.13 đem đến những thay đổi hào nhoáng bề ngoài như cú pháp F-String và tắt GIL, thì **Python 3.14 (2025) và Python 3.15 (2026+)** đi sâu vào tái cấu trúc hệ thống nền tảng:
- **Thời gian khởi động (Startup Time) siêu tốc**: Cơ chế **Deferred Evaluation of Annotations (PEP 649 / PEP 749)** giúp giảm đáng kể thời gian nạp các thư viện khổng lồ như Pandas, PyTorch, FastAPI.
- **Thư viện chuẩn mới `annotationlib`**: Cung cấp cách thức chính thống để soi và đánh giá kiểu dữ liệu mà không sợ lỗi tham chiếu xuôi (Forward References).
- **Template Strings (PEP 750)**: Mở ra cơ chế tạo chuỗi an toàn chống lỗi tiêm nhiễm mã độc (SQL Injection / XSS).
- **Free-threaded Runtime ổn định tuyệt đối**: Hoàn thiện các công cụ profiling, tracing, và gỡ lỗi khi chạy đa luồng không GIL trên quy mô máy chủ doanh nghiệp.

---

## 1. Bản Chất PEP 649 & PEP 749: Trì Hoãn Phân Giải Chú Thích Kiểu

### Vấn đề trong các phiên bản Python cũ:
Trong Python 3.7 - 3.13, khi một file code được `import`, Python phải thực thi và phân giải ngay lập tức tất cả các Type Annotations.
Hậu quả:
1. **Làm chậm thời gian khởi động**: Các ứng dụng microservice hoặc serverless (AWS Lambda) mất nhiều thời gian cold-start chỉ để phân giải kiểu.
2. **Lỗi Forward Reference (Tham chiếu xuôi)**: Khi bạn chú thích kiểu của một class mà class đó chưa được khai báo ở phía trên, Python ném lỗi `NameError`. Lập trình viên phải dùng chuỗi `"MyClass"` hoặc dòng `from __future__ import annotations` (vốn biến mọi annotation thành chuỗi text thuần túy, làm khó các thư viện như Pydantic hay FastAPI).

### Giải pháp trong Python 3.14 & 3.15:
- Python tạo ra một **hàm đánh giá lười (Lazy Evaluation Function)** cho mỗi khối annotation.
- Các chú thích kiểu **chỉ được tính toán khi thực sự có ai đó yêu cầu đọc chúng**!
- Nếu không có ai hỏi đến, chi phí tính toán là **bằng 0 (Zero Cost)**!

---

## 2. Thư Viện Chuẩn Mới: `annotationlib`

Từ Python 3.14 trở đi, Python bổ sung module `annotationlib` với hàm `get_annotations()` hỗ trợ 3 chế độ định dạng:

```mermaid
flowchart TD
    Func["Hàm: def tinh(x: int) -> str: ..."] --> AnnLib["annotationlib.get_annotations(tinh, format=...)"]
    AnnLib --> F1["Format.VALUE\n{'x': int, 'return': str}\n(Đánh giá ra kiểu thật)"]
    AnnLib --> F2["Format.FORWARDREF\n{'x': int, 'return': ForwardRef('str')}\n(Không làm sập nếu chưa import)"]
    AnnLib --> F3["Format.SOURCE\n{'x': 'int', 'return': 'str'}\n(Chuỗi mã nguồn thô)"]
```

```python
import annotationlib

def xu_ly_giao_dich(tai_khoan_id: int, so_tien: float) -> dict[str, str | float]:
    return {"id": str(tai_khoan_id), "amount": so_tien}

# 1. Lấy kiểu thực tế (VALUE):
kieu_that = annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.VALUE)
print(kieu_that)
# {'tai_khoan_id': <class 'int'>, 'so_tien': <class 'float'>, 'return': dict[str, str | float]}

# 2. Lấy chuỗi nguồn gốc (SOURCE):
kieu_nguon = annotationlib.get_annotations(xu_ly_giao_dich, format=annotationlib.Format.SOURCE)
print(kieu_nguon)
# {'tai_khoan_id': 'int', 'so_tien': 'float', 'return': 'dict[str, str | float]'}
```

---

## 3. Tổng Hợp Các Thông Số Runtime Quan Trọng Trên Python 3.15

Bạn có thể tra cứu nhanh cấu hình và năng lực của môi trường Python hiện tại:

```python
import sys

print("Phiên bản :", sys.version)
print("Thứ tự byte (Endian):", sys.byteorder) # Thường là 'little' trên x86_64 và ARM
print("Cờ tối ưu hóa (-O):", sys.flags.optimize)

if hasattr(sys, "_is_gil_enabled"):
    print("Trạng thái GIL:", "BẬT" if sys._is_gil_enabled() else "TẮT (Free-threaded 🚀)")
```

---

## 4. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết hàm kiểm tra tương thích module `annotationlib`
Hãy viết một hàm `kiem_tra_ho_tro_typing(doi_tuong)` nhận vào một hàm hoặc class:
- Nếu runtime hỗ trợ `annotationlib`, in ra các annotation ở dạng `Format.VALUE`.
- Nếu đang chạy trên các phiên bản Python cũ hơn, dùng fallback an toàn bằng thuộc tính `getattr(doi_tuong, '__annotations__', {})`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def kiem_tra_ho_tro_typing(doi_tuong):
    try:
        import annotationlib
        return annotationlib.get_annotations(doi_tuong, format=annotationlib.Format.VALUE)
    except (ImportError, AttributeError):
        return getattr(doi_tuong, "__annotations__", {})

def ham_test(a: int, b: str) -> bool:
    return True

print("Annotations trích xuất:", kiem_tra_ho_tro_typing(ham_test))
# Hoạt động an toàn 100% trên cả Python 3.10 lẫn Python 3.15+!
```
</details>

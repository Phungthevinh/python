# 📘 BÀI 02: PHÒNG CHỐNG CODE INJECTION VÀ TẤN CÔNG DUYỆT THƯ MỤC

---

## 💡 1. Tại Sao Hàm `eval()` Lại Được Gọi Là "Hiểm Họa Chết Người"?

Nhiều người mới học khi muốn chuyển một chuỗi văn bản dạng `"{'ten': 'Nam', 'tuoi': 20}"` thành một Dictionary thường tiện tay dùng hàm **`eval()`**:
```python
# ❌ TUYỆT ĐỐI KHÔNG BAO GIỜ DÙNG:
du_lieu = eval(chuoi_nguoi_dung_gui_len)
```

> 🧠 **Ẩn dụ đời thực:**
> - **Dùng `eval()`**: Giống như bạn **mời một người lạ vào nhà và trao cho họ chìa khóa vạn năng cùng toàn quyền hành động trong nhà bạn**: Nếu người đó tử tế, họ ngồi uống nước. Nhưng nếu là kẻ gian, họ có thể mở két sắt lấy tiền, sao chép tài liệu mật, thậm chí châm lửa phóng hỏa thiêu rụi cả ngôi nhà!
> - Với `eval()`, kẻ xấu chỉ cần gửi lên đoạn mã: `__import__('os').system('rmdir /s /q C:\\')` hoặc mã tải mã độc tống tiền về máy chủ. Chương trình của bạn sẽ **ngây thơ thực thi dòng lệnh đó với toàn quyền của CPU**!

### Tấn công duyệt thư mục (Path Traversal Attack) là gì?
> 🧠 **Ẩn dụ đời thực:** Giống như một vị khách bước vào quán cà phê và xin phép nhân viên đi nhờ vào phòng vệ sinh ở cuối hành lang. Nhưng thay vì vào nhà vệ sinh, vị khách lại lén trèo qua cửa sổ phía sau để chui thẳng vào phòng ngủ riêng của chủ quán để lục lọi đồ đạc!
> Trong lập trình, khi bạn cho người dùng tải tệp ảnh bằng tên file, hacker sẽ gõ tên file là: `../../../../etc/passwd` hoặc `../../Windows/System32/config/SAM` để thoát ra khỏi thư mục web và đọc trộm các file bí mật của hệ điều hành!

---

## 🛠️ 2. Cú Pháp & Bảng So Sánh Kỹ Thuật

### 2.1. So sánh `eval()` vs `ast.literal_eval()`

| Tiêu chí | Hàm `eval()` | Hàm `ast.literal_eval()` |
| :--- | :--- | :--- |
| **Khả năng thực thi mã** | Thực thi **mọi lệnh Python bất kỳ** (kể cả xóa ổ cứng, gọi mạng) | **Chỉ phân tích cấu trúc dữ liệu thuần túy** (chuỗi, số, list, dict, tuple, bool, None) |
| **Khi gặp mã độc** | Chạy mã độc ngay lập tức và gây hậu quả khôn lường | Lập tức ném ngoại lệ `ValueError` hoặc `SyntaxError` và chặn đứng cuộc tấn công |
| **Khuyên dùng** | **Cấm dùng** trên mọi dữ liệu nhận từ người dùng | **Chuẩn an toàn 100%** cho việc parse dữ liệu dạng Python literal |

### 2.2. Kiểm tra ranh giới thư mục an toàn với `pathlib.Path`
```python
from pathlib import Path

thu_muc_goc = Path("/var/www/uploads").resolve()
tep_nguoi_dung_yeu_cau = (thu_muc_goc / ten_file_dau_vao).resolve()

# Kiểm tra xem đường dẫn đích có thực sự nằm BÊN TRONG thư mục gốc hay không:
if not tep_nguoi_dung_yeu_cau.is_relative_to(thu_muc_goc):
    raise PermissionError("Cảnh báo: Phát hiện hành vi vượt ranh giới thư mục!")
```

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn triển khai hoàn chỉnh trong file [02_phong_chong_lo_hong_web_va_injection.py](02_phong_chong_lo_hong_web_va_injection.py):

```python
import ast
from pathlib import Path
import tempfile

# 1. Phân tích chuỗi an toàn không lo Code Injection
def phan_tich_chuoi_an_toan(chuoi: str):
    try:
        return ast.literal_eval(chuoi)
    except (ValueError, SyntaxError) as e:
        print(f"  ❌ Phát hiện chuỗi không hợp lệ hoặc chứa mã độc: {e}")
        return None

# 2. Đọc tệp tin an toàn chống Path Traversal
def doc_tep_tin_an_toan(thu_muc_goc: Path, ten_tep: str) -> str:
    duong_dan_dich = (thu_muc_goc / ten_tep).resolve()
    
    # Kiểm tra ranh giới an toàn
    if not duong_dan_dich.is_relative_to(thu_muc_goc.resolve()):
        return "🚨 CẢNH BÁO BẢO MẬT: Phát hiện tấn công Path Traversal! Từ chối truy cập."
    
    if duong_dan_dich.exists() and duong_dan_dich.is_file():
        return duong_dan_dich.read_text(encoding="utf-8")
    return f"Không tìm thấy tệp {ten_tep}"
```

### Chạy file thực thi:
```bash
python 12_Bao_Mat_Va_Cryptography/02_phong_chong_lo_hong_web_va_injection.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 12_02: PHÒNG CHỐNG CÁC LỖ HỔNG BẢO MẬT PHỔ BIẾN TRONG PYTHON
======================================================================

--- 1. PHÒNG CHỐNG CODE INJECTION (EVAL LÀ HIỂM HỌA) ---
--- INPUT 1 ---: Chuỗi an toàn: {'role': 'user', 'permissions': ['read']}
--- OUTPUT 1 ---: Phân tích thành công: {'role': 'user', 'permissions': ['read']} (Kiểu: dict)

--- INPUT 2 ---: Chuỗi chứa mã độc: __import__('os').system('echo HACKED')
--- OUTPUT 2 ---:
  ❌ Phát hiện chuỗi không hợp lệ hoặc chứa mã độc: malformed node or string on line 1: Call(...)
  * Kết quả: None (Mã độc bị vô hiệu hóa an toàn 100%!)

--- 2. PHÒNG CHỐNG TẤN CÔNG DUYỆT THƯ MỤC (PATH TRAVERSAL) ---
--- INPUT ---: Yêu cầu file 'baocao.txt' và '../../Windows/win.ini'
--- OUTPUT ---:
  * Đọc file hợp lệ: Dữ liệu báo cáo công khai.
  * Đọc file tấn công: 🚨 CẢNH BÁO BẢO MẬT: Phát hiện tấn công Path Traversal! Từ chối truy cập.

======================================================================
✅ Hoàn tất bài học!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Chỉ lọc chuỗi `../` một cách thô sơ bằng `replace`
Nhiều lập trình viên nghĩ rằng chỉ cần viết `ten_file.replace("../", "")` là an toàn.  
Hacker tinh quái sẽ nhập vào: `....//....//` hoặc `..;/` hoặc dùng ký tự mã hóa URL `%2e%2e%2f`. Khi hàm `replace` xóa đi một lần `../`, chuỗi còn lại sẽ tự động chập lại thành `../` mới!  
**Cách sửa duy nhất:** Dùng hàm chuẩn hóa đường dẫn tuyệt đối `.resolve()` kết hợp với `.is_relative_to()`.

### ⚠️ Bẫy 2: Hiểm họa của việc nạp dữ liệu không kiểm soát với module `pickle`
Trong Python, module `pickle` dùng để serialize đối tượng Python sang file nhị phân. Nhưng `pickle.loads()` có thể bị hacker chèn hàm độc hại `__reduce__` để kích hoạt mã điều khiển máy tính khi nạp file!  
**Nguyên tắc:** Tuyệt đối không bao giờ dùng `pickle` để nhận dữ liệu qua mạng từ người dùng lạ. Hãy dùng định dạng chuẩn mở như **`json`**!

### ⚠️ Bẫy 3: Truyền `shell=True` trong `subprocess` khi có tham số người dùng
Nếu viết `subprocess.run(f"ping {ip_nguoi_dung}", shell=True)`, hacker có thể nhập `8.8.8.8 && rm -rf /` để nối thêm lệnh xóa sạch máy chủ. Luôn dùng danh sách tham số `["ping", ip_nguoi_dung]` và để `shell=False`.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Xây dựng hàm làm sạch tên tệp an toàn (Safe Filename Sanitizer)
Khi người dùng tải lên một tệp có tên chứa các ký tự nguy hiểm hoặc đường dẫn như `"../../anh_dai_dien?.png"`, hãy viết hàm `lam_sach_ten_file(ten_goc: str) -> str` để trích xuất chỉ lấy phần tên tệp hợp lệ (ở đây là `"anh_dai_dien.png"`).

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import re
from pathlib import Path

def lam_sach_ten_file(ten_goc: str) -> str:
    # 1. Chỉ lấy phần tên tệp (bỏ qua mọi tiền tố thư mục / hoặc \)
    ten_thuan = Path(ten_goc).name
    
    # 2. Loại bỏ các ký tự đặc biệt nguy hiểm trên hệ điều hành, chỉ giữ lại chữ, số, gạch dưới và dấu chấm
    ten_an_toan = re.sub(r"[^\w\-.]", "_", ten_thuan)
    return ten_an_toan

# Chạy thử:
ten_nguy_hiem = "../../../hack_server<script>?.png"
print(f"Tên file đã làm sạch: {lam_sach_ten_file(ten_nguy_hiem)}")
# In ra: hack_server_script__.png
```
</details>

---

### 📌 Bài tập 2: Tính toán biểu thức số học an toàn bằng `ast`
Viết hàm `tinh_bieu_thuc_an_toan(bieu_thuc: str) -> float | None` chỉ cho phép tính các phép toán cộng, trừ, nhân, chia trên số thực (ví dụ `"10 + 5 * 2"`). Nếu biểu thức chứa bất kỳ lời gọi hàm hay biến nguy hiểm nào, từ chối thực hiện.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import ast
import operator

# Bảng các toán tử cho phép
CAC_PHEP_TOAN = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
CAC_PHEP_TOAN_MOT_NGOI = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

def tinh_node(node):
    # Loại trừ bool vì trong Python isinstance(True, int) == True!
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    elif isinstance(node, ast.UnaryOp) and type(node.op) in CAC_PHEP_TOAN_MOT_NGOI:
        return CAC_PHEP_TOAN_MOT_NGOI[type(node.op)](tinh_node(node.operand))
    elif isinstance(node, ast.BinOp) and type(node.op) in CAC_PHEP_TOAN:
        trai = tinh_node(node.left)
        phai = tinh_node(node.right)
        return CAC_PHEP_TOAN[type(node.op)](trai, phai)
    else:
        raise ValueError("Phát hiện biểu thức không được phép!")

def tinh_bieu_thuc_an_toan(bt: str) -> float | None:
    try:
        cay = ast.parse(bt, mode="eval")
        return tinh_node(cay.body)
    except Exception as e:
        print(f"Từ chối: {e}")
        return None

# Chạy thử:
print("10 + 5 * 2 =", tinh_bieu_thuc_an_toan("10 + 5 * 2"))  # In ra: 20
print("Thử chèn mã độc:", tinh_bieu_thuc_an_toan("__import__('os').system('calc')"))  # Bị từ chối an toàn!
```
</details>

# 🖥️ BÀI 05: TƯƠNG TÁC HỆ ĐIỀU HÀNH & TIẾN TRÌNH CON (OS, SYS, SHUTIL, SUBPROCESS)

> **Góc nhìn người học**: Bạn hãy tưởng tượng chương trình Python của bạn giống như **một người thợ đang ngồi trong một căn phòng làm việc**. Để làm được việc lớn, người thợ cần:
> 1. Hỏi người quản lý thông tin xung quanh: Tôi đang chạy trên Windows hay Linux? Khách hàng truyền tham số gì? Biến môi trường mật khẩu DB là gì? ➔ **Mô-đun `os` và `sys`**.
> 2. Dọn dẹp, sao chép cả một thùng tài liệu nặng, di chuyển cặp hồ sơ qua bàn khác ➔ **Mô-đun `shutil`**.
> 3. Cầm bộ đàm gọi một người thợ chuyên trách khác bên ngoài (như gọi Git, FFmpeg, Ping mạng) làm hộ một việc rồi báo cáo kết quả về ➔ **Mô-đun `subprocess`**!

---

## 1. Khái Niệm Là Gì & Khi Nào Cần Tương Tác Hệ Điều Hành?

Khi viết các script tự động hóa (Automation scripts), quản trị máy chủ, DevOps:
- Bạn cần đọc biến môi trường chứa API Key bí mật thay vì ghi lộ liễu vào code (`os.environ`).
- Bạn cần sao chép cả thư mục dự án sang ổ cứng sao lưu hoặc nén file (`shutil`).
- Bạn cần chạy lệnh `git pull` hoặc nén video bằng công cụ dòng lệnh `ffmpeg` và lấy kết quả trả về trong code Python (`subprocess`).

---

## 2. Bảng Phân Vai Các Thư Viện

| Mô-đun | Vai trò chính | Các hàm / thuộc tính tiêu biểu |
| :--- | :--- | :--- |
| **`sys`** | Tương tác trực tiếp với trình thông dịch Python | `sys.argv` (tham số dòng lệnh), `sys.exit()` (thoát chương trình), `sys.path`, `sys.version` |
| **`os`** | Tương tác với môi trường hệ điều hành | `os.environ.get("KEY")`, `os.name`, `os.sep`, `os.cpu_count()` |
| **`shutil`** | Thao tác cấp cao trên tệp tin & thư mục (High-level File Operations) | `shutil.copy()`, `shutil.copytree()`, `shutil.move()`, `shutil.rmtree()`, `shutil.which()` |
| **`subprocess`** | Khởi chạy và điều khiển tiến trình bên ngoài | `subprocess.run(["cmd", "arg1"], capture_output=True, text=True, check=True)` |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `05_os_sys_shutil_subprocess.py`.

### 3.1. Chạy lệnh hệ thống an toàn bằng `subprocess.run()`
```python
import subprocess
import sys

# Chạy lệnh python in phiên bản, bắt lấy kết quả đầu ra
ket_qua = subprocess.run(
    [sys.executable, "-c", "print('Xin chào từ tiến trình con!')"],
    capture_output=True, # Thu thập stdout và stderr
    text=True,           # Tự động giải mã bytes thành chuỗi str
    check=True           # Ném ngoại lệ CalledProcessError nếu mã lỗi != 0
)

print("Mã thoát (Returncode):", ket_qua.returncode) # 0
print("Nội dung in ra       :", ket_qua.stdout.strip())
```
**Output tương ứng:**
```text
Mã thoát (Returncode): 0
Nội dung in ra       : Xin chào từ tiến trình con!
```

### 3.2. Sao chép và xóa thư mục bằng `shutil`
```python
import shutil
from pathlib import Path

# Sao chép cả thư mục ảnh sang thư mục backup
# shutil.copytree("hinh_anh", "backup_hinh_anh")

# Xóa vĩnh viễn cả thư mục (kể cả khi thư mục đang có file con)
# shutil.rmtree("thu_muc_tam")

# Kiểm tra xem công cụ git có cài trên máy hay không
duong_dan_git = shutil.which("git")
print("Đường dẫn Git:", duong_dan_git)
```

### 3.3. Thao tác tệp tin an toàn tuyệt đối (Safe File Operations: Atomic Write & `os.replace`)
Khi ứng dụng ghi dữ liệu quan trọng (cấu hình, database, tiến trình công việc), việc dùng `open(file, "w")` trực tiếp tiềm ẩn rủi ro: nếu mất điện hoặc chương trình bị crash ngay lúc đang ghi, tệp cũ bị xóa trắng nhưng tệp mới chưa kịp ghi xong -> **dữ liệu bị hỏng hoàn toàn (0 byte)!**

**Giải pháp Ghi nguyên tử (Atomic Write):**
1. Ghi dữ liệu ra một tệp tạm thời `.tmp` trong cùng thư mục.
2. Dùng `os.replace(tep_tam, tep_that)`: Ở cấp hệ điều hành (POSIX & Windows), đây là một thao tác tráo đổi nguyên tử (Atomic). File cũ chỉ bị thay thế khi file mới đã ghi thành công 100%!

```python
import os
import shutil
from pathlib import Path

def ghi_tep_an_toan(duong_dan: Path, noi_dung: str) -> None:
    # 1. Kiểm tra dung lượng đĩa trước khi ghi
    dung_luong = shutil.disk_usage(duong_dan.parent)
    if dung_luong.free < len(noi_dung.encode("utf-8")) + 1024 * 1024:
        raise OSError("Ổ đĩa không đủ dung lượng trống!")

    # 2. Ghi ra tệp tạm cùng thư mục (dùng with_name để không đụng file cùng tên khác đuôi)
    tep_tam = duong_dan.with_name(f"{duong_dan.name}.tmp")
    tep_tam.write_text(noi_dung, encoding="utf-8")

    # 3. Tráo đổi nguyên tử (Atomic Replace)
    os.replace(tep_tam, duong_dan)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Cực kỳ nguy hiểm: Dùng `shell=True` trong `subprocess`
```python
# ❌ LỖI BẢO MẬT BỊ TIN TẶC TẤN CÔNG (COMMAND INJECTION):
ten_file = "test.txt; rm -rf /" # Người dùng ác ý nhập vào
subprocess.run(f"cat {ten_file}", shell=True) # Máy chủ bị xóa sạch!

# ✅ CÁCH VIẾT AN TOÀN TUYỆT ĐỐI: Luôn truyền danh sách (List) và shell=False (mặc định)
subprocess.run(["cat", ten_file]) # Python xử lý ten_file như 1 đối số chuỗi đơn thuần!
```

### ⚠️ Bẫy 2: Dùng `os.environ["KEY"]` bị văng lỗi KeyError
Nếu biến môi trường chưa được cài đặt trong máy, `os.environ["KEY"]` sẽ ném ra `KeyError`.
- **Cách viết an toàn**: Luôn dùng `os.environ.get("KEY", "gia_tri_mac_dinh")`.

### ⚠️ Bẫy 3: Ghi đè file trực tiếp làm rỗng tệp khi mất điện
Dùng `with open("data.json", "w")` sẽ lập tức xóa sạch nội dung cũ ngay khi mở file. Nếu đúng tích tắc đó hệ thống bị mất điện, file trở thành 0 bytes và không thể cứu vãn. Luôn sử dụng kỹ thuật Atomic Write với `os.replace()`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tự động sao lưu một file quan trọng kèm dấu thời gian
Viết hàm `sao_luu_file(duong_dan: str)`: Sử dụng `shutil.copy()` để tạo ra một bản sao lưu có tên dạng `filename.YYYYMMDD_HHMMSS.bak`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import shutil
from pathlib import Path
from datetime import datetime

def sao_luu_file(duong_dan_goc: str) -> str:
    p = Path(duong_dan_goc)
    if not p.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp {duong_dan_goc}")

    thoi_gian = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_bak = p.parent / f"{p.stem}.{thoi_gian}{p.suffix}.bak"
    shutil.copy(p, file_bak)
    return str(file_bak)

# Thử nghiệm:
# sao_luu_file("cau_hinh.json") -> "cau_hinh.20261110_105000.json.bak"
```
</details>

---

### 📝 Bài tập 2: Đo độ trễ mạng bằng lệnh Ping qua Subprocess
Viết script gọi lệnh ping tới địa chỉ `8.8.8.8` (Google DNS), thiết lập thời gian chờ tối đa `timeout=3` giây, kiểm tra xem máy tính có đang kết nối Internet hay không.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import subprocess
import platform

def kiem_tra_internet() -> bool:
    # Trên Windows cờ ping là '-n 1', trên Linux/macOS là '-c 1'
    flag = "-n" if platform.system() == "Windows" else "-c"
    cmd = ["ping", flag, "1", "8.8.8.8"]

    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=3.0)
        return res.returncode == 0
    except (subprocess.TimeoutExpired, Exception):
        return False

print("Có mạng Internet:", kiem_tra_internet())
```
</details>

---

### 📝 Bài tập 3: Dọn dẹp các thư mục rác `__pycache__`
Viết hàm quét toàn bộ thư mục hiện tại, tìm tất cả các thư mục con có tên `__pycache__` và dùng `shutil.rmtree()` để xóa sạch chúng.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import shutil
from pathlib import Path

def don_dep_pycache(thu_muc_goc: str = "."):
    p = Path(thu_muc_goc)
    dem = 0
    for folder in p.rglob("__pycache__"):
        if folder.is_dir():
            shutil.rmtree(folder)
            print(f"🗑️ Đã xóa: {folder}")
            dem += 1
    print(f"✅ Hoàn tất dọn dẹp {dem} thư mục __pycache__!")

# don_dep_pycache()
```
</details>


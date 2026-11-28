# 💻 BÀI 03: XÂY DỰNG CÔNG CỤ DÒNG LỆNH (CLI) CHUYÊN NGHIỆP VỚI ARGPARSE

> **Góc nhìn người học**: Mỗi khi bạn gõ lệnh trong terminal như `git commit -m "Sửa lỗi"` hay `docker run -p 8080:80`, bạn có bao giờ thắc mắc: *Làm sao chương trình hiểu được `-m` là gì, `-p` là gì, và tại sao khi gõ `--help` nó lại tự động in ra cuốn cẩm nang hướng dẫn đẹp đẽ đến thế?* Bạn hoàn toàn có thể tự tay tạo ra những công cụ dòng lệnh đẳng cấp thế giới như vậy chỉ với thư viện chuẩn **`argparse`** của Python!

---

## 1. Khái Niệm Là Gì & Tại Sao Nên Dùng `argparse` Thay Vì `sys.argv`?

Cách thô sơ nhất để lấy tham số dòng lệnh là dùng danh sách `sys.argv`:
```python
# Cách thô sơ bằng sys.argv
import sys
ten_file = sys.argv[1] # Dễ sập với IndexError nếu người dùng quên gõ tham số!
```
Hạn chế của `sys.argv`:
- Bạn phải tự viết code kiểm tra độ dài danh sách, tự ép kiểu `int()`, tự bắt lỗi.
- Không thể tự động sinh bảng hướng dẫn sử dụng `--help`.
- Rất khó xử lý các cờ tùy chọn có thứ tự ngẫu nhiên như `-v`, `--port 8080`.

**`argparse`** giải quyết trọn vẹn:
- Tự động phân tích cú pháp tham số dòng lệnh.
- Tự động sinh giao diện `--help` chuẩn mực.
- Tự động kiểm tra kiểu dữ liệu, nếu người dùng truyền chữ vào tham số yêu cầu số nguyên, nó sẽ báo lỗi và hướng dẫn cú pháp chuẩn ngay lập tức.

---

## 2. Bảng Phân Biệt Các Loại Tham Số Trong Argparse

| Khái niệm | Cú pháp khai báo | Cách người dùng truyền lệnh | Tính chất |
| :--- | :--- | :--- | :--- |
| **Positional Argument** (Tham số vị trí) | `parser.add_argument("filename")` | `python app.py data.csv` | **Bắt buộc phải có**, thứ tự cố định |
| **Optional Argument** (Cờ tùy chọn) | `parser.add_argument("-p", "--port")` | `python app.py --port 8000` | Tùy chọn, có thể đặt ở bất kỳ đâu |
| **Ép kiểu tự động** | `type=int` hoặc `type=float` | Tự động chuyển `"8000"` thành số `8000` | Báo lỗi nếu gõ sai kiểu dữ liệu |
| **Cờ bật tắt (Flag)** | `action="store_true"` | `python app.py --verbose` | Nếu có cờ thì là `True`, không có là `False` |
| **Giá trị mặc định** | `default=8080` | Khi người dùng không truyền `--port` | Tự động nhận giá trị mặc định |
| **Giới hạn lựa chọn** | `choices=["json", "csv"]` | Chỉ chấp nhận 1 trong các giá trị quy định | Báo lỗi nếu gõ `"xml"` |
| **Subparsers** (Lệnh con) | `subparsers = parser.add_subparsers()` | `python app.py chao ...` hoặc `python app.py xuat ...` | Tạo các nhánh lệnh chuyên biệt như Git |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm tại `03_argparse_lam_cong_cu_dong_lenh.py`.

### 3.1. Tạo CLI phân nhánh lệnh con (Subcommands)
```python
import argparse

parser = argparse.ArgumentParser(prog="mytool", description="Công cụ tiện ích")
sub = parser.add_subparsers(dest="action")

# Tạo lệnh 'sao-chep'
p_copy = sub.add_parser("copy", help="Sao chép tệp tin")
p_copy.add_argument("nguon", help="Đường dẫn file nguồn")
p_copy.add_argument("dich", help="Đường dẫn file đích")
p_copy.add_argument("-f", "--force", action="store_true", help="Ghi đè không hỏi")

# Chạy thử nghiệm phân tích
args = parser.parse_args(["copy", "a.txt", "b.txt", "--force"])
print(f"Lệnh: {args.action} | Nguồn: {args.nguon} | Đích: {args.dich} | Ghi đè: {args.force}")
```
**Output tương ứng:**
```text
Lệnh: copy | Nguồn: a.txt | Đích: b.txt | Ghi đè: True
```

### 3.2. Kết quả khi chạy file `03_argparse_lam_cong_cu_dong_lenh.py`
```text
[THỰC THI 1: Chạy lệnh 'chao' cơ bản]
  👋 Chào Văn An! Năm nay 18 tuổi rồi hả?

[THỰC THI 2: Chạy lệnh 'chao' có cờ --tuoi và --trang-trong]
  👔 Kính gửi ông/bà Nguyễn Văn An (28 tuổi), chúc một ngày tốt lành!

[THỰC THI 3: Chạy lệnh 'xuat-file' với --dinh-dang csv]
  💾 Đang xuất báo cáo ra file 'bao_cao_doanh_thu.csv' với định dạng: CSV...
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Dùng `type=bool` cho cờ bật tắt
```python
# ❌ LỖI RẤT PHỔ BIẾN:
parser.add_argument("--kich-hoat", type=bool)
# Khi người dùng gõ: --kich-hoat False
# bool("False") trong Python vẫn là True (vì chuỗi không rỗng)!

# ✅ CÁCH SỬA ĐÚNG: Luôn dùng action="store_true"
parser.add_argument("--kich-hoat", action="store_true")
```

### ⚠️ Bẫy 2: Thoát chương trình khi phân tích sai trong Unit Test
Mặc định khi người dùng truyền sai tham số, `parser.parse_args()` sẽ tự động in thông báo lỗi và gọi `sys.exit(2)` làm tắt luôn tiến trình Python. Nếu bạn đang viết Unit test cho CLI, hãy bắt lỗi `SystemExit` hoặc dùng `exit_on_error=False` (từ Python 3.9+).

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết CLI máy tính bỏ túi 4 phép tính
Tạo script dòng lệnh `may_tinh.py`:
- Nhận 2 số thực: `so1` và `so2` (tham số vị trí).
- Nhận cờ phép tính: `-o` hoặc `--phep-tinh` với các lựa chọn (`choices=['cong', 'tru', 'nhan', 'chia']`, mặc định là `'cong'`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import argparse

def main():
    parser = argparse.ArgumentParser(prog="may_tinh", description="Máy tính CLI mini")
    parser.add_argument("so1", type=float, help="Số thứ nhất")
    parser.add_argument("so2", type=float, help="Số thứ hai")
    parser.add_argument(
        "-o", "--phep-tinh",
        choices=["cong", "tru", "nhan", "chia"],
        default="cong",
        help="Phép tính cần thực hiện (mặc định: cong)"
    )

    args = parser.parse_args()

    if args.phep_tinh == "cong":
        kq = args.so1 + args.so2
    elif args.phep_tinh == "tru":
        kq = args.so1 - args.so2
    elif args.phep_tinh == "nhan":
        kq = args.so1 * args.so2
    elif args.phep_tinh == "chia":
        if args.so2 == 0:
            print("❌ Lỗi: Không thể chia cho 0!")
            return
        kq = args.so1 / args.so2

    print(f"👉 Kết quả phép {args.phep_tinh}: {kq}")

if __name__ == "__main__":
    main()
```
</details>

---

### 📝 Bài tập 2: CLI tải tệp tin có thanh tiến trình và giới hạn tốc độ
Tạo công cụ CLI tải file:
- Tham số vị trí `url`: Địa chỉ trang cần tải.
- Tham số tùy chọn `--output` (hoặc `-o`): Tên file lưu lại, mặc định là `"downloaded_file.bin"`.
- Cờ `--verbose` (hoặc `-v`): Hiển thị chi tiết nhật ký quá trình tải.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import argparse

parser = argparse.ArgumentParser(prog="downloader", description="Trình tải file CLI")
parser.add_argument("url", type=str, help="URL tệp tin cần tải")
parser.add_argument("-o", "--output", default="downloaded_file.bin", help="Tên file lưu lại")
parser.add_argument("-v", "--verbose", action="store_true", help="Chế độ hiển thị nhật ký chi tiết")

# Giả lập tham số kiểm tra
args = parser.parse_args(["https://example.com/data.zip", "-o", "du_lieu.zip", "-v"])
if args.verbose:
    print(f"[VERBOSE] Đang kết nối tới máy chủ: {args.url}...")
print(f"Đang lưu tệp vào '{args.output}'...")
```
</details>

---

### 📝 Bài tập 3: CLI quản lý người dùng với 2 lệnh con `add` và `list`
Tạo CLI `user_manager`:
- Lệnh con `add`: Nhận tham số bắt buộc `username`, cờ tùy chọn `--role` (giá trị có thể là `'admin'` hoặc `'user'`, mặc định là `'user'`).
- Lệnh con `list`: Cờ `--all` hiển thị cả người dùng bị khóa.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import argparse

parser = argparse.ArgumentParser(prog="user_manager")
sub = parser.add_subparsers(dest="command", required=True)

# Lệnh add
p_add = sub.add_parser("add", help="Thêm người dùng mới")
p_add.add_argument("username", help="Tên tài khoản")
p_add.add_argument("--role", choices=["admin", "user"], default="user", help="Vai trò người dùng")

# Lệnh list
p_list = sub.add_parser("list", help="Xem danh sách người dùng")
p_list.add_argument("--all", action="store_true", help="Hiện toàn bộ danh sách")

# Thử nghiệm lệnh add
args = parser.parse_args(["add", "nguyen_an", "--role", "admin"])
print(f"-> Thêm user '{args.username}' với quyền '{args.role}' thành công!")
```
</details>


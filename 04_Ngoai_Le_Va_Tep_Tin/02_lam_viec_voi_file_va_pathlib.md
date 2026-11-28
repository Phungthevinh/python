# 📘 BÀI 02: LÀM VIỆC VỚI TỆP TIN VÀ THƯ VIỆN PATHLIB HIỆN ĐẠI

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, bạn sẽ làm chủ toàn bộ kỹ năng thao tác với tệp tin (File I/O) và hệ thống thư mục theo phong cách Pythonic hiện đại nhất:
1. **Bản chất lưu trữ dữ liệu**: Tại sao cần lưu File? Phân biệt Tệp văn bản (Text File `.txt`, `.py`, `.md`) và Tệp nhị phân (Binary File `.png`, `.pdf`, `.bin`).
2. **Nỗi khổ ngày xưa (`os.path`) vs Vị cứu tinh `pathlib.Path` (PEP 428)**: Chấm dứt ác mộng dấu gạch chéo ngược Windows `\` và gạch xuôi Unix `/`.
3. **Cẩm nang toàn tập các thao tác với `pathlib.Path`**:
   - Khởi tạo đường dẫn: `Path.cwd()`, `Path.home()`, `Path(__file__).parent`.
   - Toán tử `/` ghép đường dẫn trực quan.
   - Bóc tách thành phần đường dẫn: `.name`, `.stem`, `.suffix`, `.suffixes`, `.parent`, `.parents`, `.parts`.
   - Kiểm tra và đo đạc: `.exists()`, `.is_file()`, `.is_dir()`, `.stat()` (dung lượng byte, thời gian sửa đổi).
   - Biến đổi đường dẫn: `.resolve()`, `.with_name()`, `.with_suffix()`, `.relative_to()`.
   - Thao tác thư mục và tệp: `.mkdir(parents=True, exist_ok=True)`, `.write_text()`, `.read_text()`, `.unlink(missing_ok=True)`.
   - Tìm kiếm và lọc tệp siêu tốc: `.iterdir()`, `.glob()`, `.rglob()` (đệ quy đa tầng).
4. **Bảng đối chiếu tra cứu nhanh**: Chuyển đổi mã nguồn từ `os.path` cũ sang `pathlib.Path` hiện đại.

---

## 💡 1. Tại Sao Cần Lưu File? (RAM vs Ổ Cứng Vĩnh Viễn)

### 1.1. Ẩn dụ thực tế cuộc sống: Bảng Viết Phấn vs Cuốn Sổ Tay
- **RAM (Bộ nhớ trong)** giống như **chiếc bảng viết phấn** trong lớp học: Bạn có thể viết và xóa tính toán rất nhanh. Nhưng cuối ngày khi bác lao công lau bảng hoặc tắt điện phòng học, **mọi thứ biến mất sạch sẽ**!
- **Ổ cứng (SSD / HDD)** giống như **cuốn sổ tay bìa da**: Bạn dùng bút mực ghi vào, cất vào ngăn kéo; 10 năm sau mở ra dữ liệu vẫn còn nguyên vẹn!

Khi chương trình Python của bạn kết thúc (hoặc khi máy tính bị mất điện, khởi động lại), mọi biến số và danh sách trong RAM đều bốc hơi. Để lưu giữ dữ liệu cho ngày mai tiếp tục làm việc, bạn bắt buộc phải **ghi dữ liệu xuống ổ cứng dưới dạng Tệp tin (File)**!

### 1.2. Phân Biệt Tệp Văn Bản (Text) vs Tệp Nhị Phân (Binary):
- **Tệp văn bản (Text File)**: Chứa các ký tự con người đọc được (`.txt`, `.py`, `.csv`, `.json`, `.md`). Luôn nên ghi rõ `encoding="utf-8"` để đảm bảo tương thích mọi phiên bản Python. *(Lưu ý: Từ **Python 3.15 (PEP 686)**, UTF-8 đã trở thành bảng mã mặc định toàn cục trên cả Windows, Linux và macOS, nhưng ghi tường minh `encoding="utf-8"` vẫn là thói quen tốt để code chạy an toàn cả trên Python 3.12–3.14).*
- **Tệp nhị phân (Binary File)**: Chứa các chuỗi byte thô `0` và `1` (`.png`, `.jpg`, `.mp3`, `.pdf`, `.zip`, `.exe`). Khi đọc ghi, ta dùng chế độ `"rb"` / `"wb"` hoặc hàm `.read_bytes()` / `.write_bytes()`.

---

## 🧭 2. Bước Tiến Vượt Bậc: Từ `os.path` Cổ Điển Đến `pathlib.Path` Hiện Đại

### 2.1. Nỗi đau ngày xưa của lập trình viên:
Trước Python 3.4, muốn thao tác đường dẫn, lập trình viên phải ghép các chuỗi văn bản bằng thư viện `os.path`.
- Trên Windows: đường dẫn dùng dấu gạch chéo ngược: `C:\Users\Admin\Desktop\bao_cao.txt` (Dấu `\` rất dễ bị nhầm thành ký tự thoát chuỗi như `\n`, `\t`!).
- Trên Linux và macOS: đường dẫn lại dùng dấu gạch xuôi: `/home/admin/desktop/bao_cao.txt`.
- Kết quả: Code viết chạy trên máy Windows thì mượt mà, nhưng đẩy lên máy chủ Linux (Ubuntu/Docker) thì bị sập nổ lỗi đường dẫn!

### 2.2. Vị cứu tinh `pathlib.Path` (OOP Path):
Từ Python 3.4 trở đi (và chuẩn hóa toàn diện trong Python 3.15+), thư viện `pathlib` ra đời. Thay vì coi đường dẫn là một chuỗi chữ đơn thuần, `pathlib` coi đường dẫn là **một Đối tượng hướng đối tượng (Object)** có đầy đủ các phương thức thông minh:

```python
from pathlib import Path

# Ghép đường dẫn siêu trực quan bằng toán tử chia '/':
thu_muc_goc = Path("du_an")
tep_tin = thu_muc_goc / "du_lieu" / "bao_cao.txt"
# Toán tử '/' tự động chọn dấu gạch đúng chuẩn cho hệ điều hành bạn đang chạy!
```

---

## 🛠️ 3. Cẩm Nang Chi Tiết Toàn Tập Các Thao Tác Với `Pathlib`

### 3.1. Các Cách Khởi Tạo Đường Dẫn Phổ Biến Nhất:
```python
from pathlib import Path

# 1. Thư mục làm việc hiện tại (Current Working Directory)
duong_dan_hien_tai = Path.cwd()

# 2. Thư mục cá nhân của người dùng (User Home Directory: C:\Users\TenBan hoặc /home/user)
thu_muc_home = Path.home()

# 3. Thư mục chứa CHÍNH FILE CODE PYTHON ĐANG CHẠY (Rất quan trọng khi đọc file tương đối!)
thu_muc_chua_code = Path(__file__).parent.resolve()

# 4. Đường dẫn tùy ý
p = Path("du_lieu/san_pham.csv")
```

---

### 3.2. Bóc Tách Các Thành Phần Của Đường Dẫn (Path Properties):
Giả sử bạn có đường dẫn: `tep = Path("D:/HocTap/Python/bao_cao.final.pdf")`

```text
D:/HocTap/Python/bao_cao.final.pdf
│   │             └───────────────┘ ---> tep.name        = "bao_cao.final.pdf" (Tên tệp đầy đủ)
│   │             └───────────┘     ---> tep.stem        = "bao_cao.final"     (Tên tệp bỏ đuôi)
│   │                         └───┘ ---> tep.suffix      = ".pdf"              (Phần mở rộng)
│   └───────────┘                   ---> tep.parent      = Path("D:/HocTap/Python") (Thư mục cha)
└─────────────────────────────────┘ ---> tep.drive       = "D:"                (Ổ đĩa trên Windows)
```

- **`tep.name`**: `"bao_cao.final.pdf"` (Tên file kèm đuôi).
- **`tep.stem`**: `"bao_cao.final"` (Phần tên chính, đã bỏ đuôi cuối cùng).
- **`tep.suffix`**: `".pdf"` (Đuôi tệp).
- **`tep.suffixes`**: `['.final', '.pdf']` (Danh sách tất cả các đuôi mở rộng).
- **`tep.parent`**: `Path("D:/HocTap/Python")` (Thư mục cha trực tiếp).
- **`tep.parents[0]`**: Thư mục cha, `tep.parents[1]` là thư mục ông nội (`D:/HocTap`).
- **`tep.parts`**: `('D:\\', 'HocTap', 'Python', 'bao_cao.final.pdf')` (Tuple từng mảnh đường dẫn).

---

### 3.3. Biến Đổi Đường Dẫn Nhanh Chóng (Transforming Paths):
```python
goc = Path("tailieu/de_an.docx")

# Đổi đuôi tệp sang .pdf:
tep_pdf = goc.with_suffix(".pdf")        # tailieu/de_an.pdf

# Đổi tên tệp giữ nguyên thư mục:
tep_moi = goc.with_name("de_an_v2.docx")  # tailieu/de_an_v2.docx

# Lấy đường dẫn tuyệt đối đầy đủ từ gốc ổ đĩa:
duong_dan_tuyet_doi = goc.resolve()      # D:\Python\tailieu\de_an.docx
```

---

### 3.4. Kiểm Tra Tồn Tại Và Thu Thập Thông Tin Tệp (`.stat()`):
```python
p = Path("data.txt")

if p.exists():
    print("Tệp hoặc thư mục có tồn tại!")
    if p.is_file():
        print("Đây là một Tệp tin thông thường.")
        # Đọc thông tin kích thước và thời gian sửa
        thong_tin = p.stat()
        dung_luong_kb = thong_tin.st_size / 1024
        print(f"Kích thước tệp: {dung_luong_kb:.2f} KB")
    elif p.is_dir():
        print("Đây là một Thư mục.")
else:
    print("Đường dẫn không tồn tại trên đĩa!")
```

---

### 3.5. Đọc & Ghi File Siêu Tốc Trong 1 Dòng Lệnh:
Không cần phải viết `f = open(...)` rồi `f.close()` rườm rà:

```python
tep = Path("ghi_chu.txt")

# 1. Ghi tệp văn bản (Luôn kèm encoding='utf-8')
tep.write_text("Xin chào Việt Nam! Học Python cùng AI.", encoding="utf-8")

# 2. Đọc toàn bộ nội dung tệp văn bản:
noi_dung = tep.read_text(encoding="utf-8")
print(noi_dung)

# 3. Ghi và Đọc tệp nhị phân:
tep_nhi_phan = Path("du_lieu.bin")
tep_nhi_phan.write_bytes(b"\x00\x01\x02\x03\xFF")
byte_doc = tep_nhi_phan.read_bytes()
```

---

### 3.6. Tạo Thư Mục Và Xóa Tệp An Toàn:
```python
thu_muc_moi = Path("du_an/baocao/thang_11")

# Tạo thư mục đa cấp (parents=True tạo cả các thư mục cha nếu chưa có)
# exist_ok=True đảm bảo nếu thư mục đã tồn tại thì KHÔNG báo lỗi!
thu_muc_moi.mkdir(parents=True, exist_ok=True)

# Xóa tệp an toàn (missing_ok=True không báo lỗi nếu file không còn nữa)
tep_rac = thu_muc_moi / "temp.log"
tep_rac.unlink(missing_ok=True)

# Xóa thư mục rỗng:
thu_muc_moi.rmdir()
```

---

### 3.7. Tìm Kiếm Tệp Siêu Tốc Với `.glob()` và `.rglob()` (Wildcard Matching)
Đây là tính năng mạnh mẽ nhất của Pathlib giúp quét sạch các file theo mẫu:
- **`p.iterdir()`**: Lấy tất cả tệp và thư mục con ở cấp trực tiếp.
- **`p.glob("*.txt")`**: Lấy tất cả tệp đuôi `.txt` trong thư mục hiện tại.
- **`p.rglob("*.py")`** (*Recursive Glob*): **Lùng sục vào TẤT CẢ các thư mục con cháu bên trong** để tìm mọi tệp `.py`!

```python
thu_muc = Path(".")

# Quét tất cả file Python trong toàn bộ dự án:
for tep_py in thu_muc.rglob("*.py"):
    print(f"Tìm thấy mã nguồn: {tep_py.name} tại {tep_py.parent}")
```

---

### 3.8. Sao Chép & Di Chuyển Tệp Trực Tiếp Với `Pathlib` (Mới Từ Python 3.14 / 3.15)
Trước Python 3.14, muốn copy hoặc move file bạn phải import thêm `shutil`. Từ **Python 3.14+**, `pathlib.Path` tích hợp sẵn các phương thức tiện lợi:
- **`p.copy(target)`** / **`p.copy_into(target_dir)`**: Sao chép tệp hoặc thư mục.
- **`p.move(target)`** / **`p.move_into(target_dir)`**: Di chuyển tệp hoặc thư mục.

```python
goc = Path("doanh_thu.txt")
ban_sao = goc.copy(Path("doanh_thu_backup.txt"))  # Sao chép không cần shutil!
dich = ban_sao.move(Path("luu_tru/doanh_thu_backup.txt"))
```
> [!NOTE]
> **Thay đổi dọn dẹp trên Python 3.14–3.15**: `PurePath.as_uri()` bị deprecated từ 3.14 (hãy dùng `Path.as_uri()`), và `PurePath.is_reserved()` đã bị gỡ bỏ trong Python 3.15.

---

## 📋 4. Bảng So Sánh Tra Cứu: `os.path` vs `pathlib.Path`

| Thao tác nghiệp vụ | Cú pháp cũ (`os`, `os.path`, `shutil`) | Cú pháp chuẩn hiện đại (`pathlib.Path`) |
| :--- | :--- | :--- |
| **Ghép đường dẫn** | `os.path.join(a, b)` | `a / b` |
| **Lấy tên file** | `os.path.basename(path)` | `path.name` |
| **Lấy tên bỏ đuôi** | `os.path.splitext(os.path.basename(p))[0]` | `path.stem` |
| **Lấy phần mở rộng** | `os.path.splitext(p)[1]` | `path.suffix` |
| **Lấy thư mục cha** | `os.path.dirname(p)` | `path.parent` |
| **Kiểm tra tồn tại** | `os.path.exists(p)` | `path.exists()` |
| **Kiểm tra là file** | `os.path.isfile(p)` | `path.is_file()` |
| **Kiểm tra là folder** | `os.path.isdir(p)` | `path.is_dir()` |
| **Lấy đường dẫn tuyệt đối** | `os.path.abspath(p)` | `path.resolve()` |
| **Tạo thư mục đa cấp** | `os.makedirs(p, exist_ok=True)` | `path.mkdir(parents=True, exist_ok=True)` |
| **Xóa tệp tin** | `os.remove(p)` | `path.unlink(missing_ok=True)` |
| **Sao chép / Di chuyển (3.14+)** | `shutil.copy(a, b)` / `shutil.move(a, b)` | `a.copy(b)` / `a.move(b)` |
| **Tìm kiếm đệ quy** | Dùng `os.walk()` viết 10 dòng | `path.rglob("*.txt")` |

---

## 📥📤 5. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh (Input / Output)

Toàn bộ mã nguồn thực thi độc lập an toàn (dùng `tempfile.TemporaryDirectory`) được cung cấp trong tệp [02_lam_viec_voi_file_va_pathlib.py](02_lam_viec_voi_file_va_pathlib.py).

### Kết quả hiển thị khi chạy `python 02_lam_viec_voi_file_va_pathlib.py`:
```text
--- 1. KHỞI TẠO ĐƯỜNG DẪN VÀ BÓC TÁCH THÀNH PHẦN ---
  * Tên tệp đầy đủ (.name)      : bao_cao.final.pdf
  * Tên tệp bỏ đuôi (.stem)     : bao_cao.final
  * Phần mở rộng (.suffix)      : .pdf
  * Tất cả các đuôi (.suffixes) : ['.final', '.pdf']

--- 2. BIẾN ĐỔI ĐƯỜNG DẪN LINH HOẠT ---
  * Đổi đuôi sang .docx (.with_suffix) : D:\HocTap\Python\du_an\bao_cao.final.docx
  * Đổi tên file mới (.with_name)      : D:\HocTap\Python\du_an\tong_ket_nam.xlsx

--- 3. THAO TÁC THƯ MỤC, ĐỌC GHI TỆP, COPY/MOVE (3.14+) VÀ TÌM KIẾM GLOB ---
  * Dung lượng tệp: 72 bytes
  * Copy bằng Path.copy() (3.14+): doanh_thu_backup.txt | exists() = True
  * Move bằng Path.move() (3.14+): doanh_thu_archive.txt | exists() = True
  [Tìm thấy]: chi_phi.txt (kích thước: 36 bytes)
  [Tìm thấy]: doanh_thu.txt (kích thước: 72 bytes)
```

---

## ⚠️ 6. Cạm Bẫy & Lỗi Sai Hay Gặp

> [!WARNING]
> **Cạm bẫy 1: Dùng `.read_text()` cho tệp khổng lồ (vài GB)**
> `.read_text()` nạp **toàn bộ** nội dung tệp vào RAM một lúc, dễ gây tràn bộ nhớ (`MemoryError`). Với tệp lớn (log server, CSV triệu dòng), hãy đọc từng dòng bằng `with p.open("r", encoding="utf-8") as f: for line in f: ...`.

> [!WARNING]
> **Cạm bẫy 2: Quên `parents=True, exist_ok=True` khi tạo thư mục**
> `Path("a/b/c").mkdir()` sẽ báo `FileNotFoundError` nếu `a/b` chưa có, hoặc `FileExistsError` nếu `c` đã tồn tại.

> [!NOTE]
> **Cạm bẫy 3: `Path.rmdir()` chỉ xóa được thư mục RỖNG**
> Nếu thư mục còn tệp bên trong, `rmdir()` ném `OSError`. Muốn xóa cả cây thư mục, dùng `shutil.rmtree(p)`.

---

## 📝 7. Bài Tập Thực Hành Tự Luyện

### Bài 1: Bóc tách và đổi tên tệp hàng loạt
Cho danh sách đường dẫn `["anh/pic1.jpeg", "anh/pic2.jpeg"]`. Dùng `Path` để tạo đường dẫn mới đổi đuôi sang `.png` và thêm tiền tố `"thumb_"` vào tên tệp.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from pathlib import Path

ds = ["anh/pic1.jpeg", "anh/pic2.jpeg"]
ket_qua = [
    Path(s).with_name(f"thumb_{Path(s).stem}.png")
    for s in ds
]
print(ket_qua)
# [WindowsPath('anh/thumb_pic1.png'), WindowsPath('anh/thumb_pic2.png')]
```
</details>

### Bài 2: Tạo thư mục, ghi tệp và sao chép bằng `Path.copy()` (Python 3.14+)
Trong `tempfile.TemporaryDirectory()`, tạo file `notes.txt` chứa `"Học Pathlib Python 3.15"`, sao chép nó sang `backup/notes_copy.txt` bằng `Path.copy()` rồi kiểm tra nội dung bản sao.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    goc = Path(tmp)
    src = goc / "notes.txt"
    src.write_text("Học Pathlib Python 3.15", encoding="utf-8")

    backup_dir = goc / "backup"
    backup_dir.mkdir(exist_ok=True)
    dst = src.copy(backup_dir / "notes_copy.txt")
    print(dst.name, "->", dst.read_text(encoding="utf-8"))
```
</details>

### Bài 3: Quét và thống kê dung lượng tệp `.py` bằng `.rglob()`
Viết hàm `thong_ke_py(thu_muc: Path)` trả về `(so_luong_file, tong_bytes)` của toàn bộ tệp `.py` trong `thu_muc` và các thư mục con.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from pathlib import Path

def thong_ke_py(thu_muc: Path) -> tuple[int, int]:
    files = list(thu_muc.rglob("*.py"))
    return len(files), sum(f.stat().st_size for f in files)

so_file, tong_byte = thong_ke_py(Path("."))
print(f"Tìm thấy {so_file} file .py, tổng {tong_byte:,} bytes")
```
</details>

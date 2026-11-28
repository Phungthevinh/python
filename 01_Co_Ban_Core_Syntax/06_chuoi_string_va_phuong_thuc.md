# 🧵 BÀI 06: CHUỖI (STRING) VÀ CÁC PHƯƠNG THỨC XỬ LÝ VĂN BẢN

> **Góc nhìn người học**: Bạn hãy tưởng tượng chuỗi (`str`) trong Python giống như một **chuỗi hạt cườm**. Mỗi hạt cườm là một ký tự được xâu theo thứ tự cố định. Khi đã xâu thành chuỗi hoàn chỉnh, bạn **không thể tháo riêng một hạt ra để thay thế** (tính bất biến), nhưng bạn hoàn toàn có thể đo đạc, cắt tỉa một đoạn, hoặc tạo ra một chuỗi hạt mới đẹp đẽ hơn từ chuỗi cũ!

---

## 1. Khái Niệm Chuỗi Là Gì & Tại Sao Cần Nắm Vững?

Hầu hết dữ liệu ta tiếp xúc hàng ngày trong lập trình đều ở dạng văn bản: họ tên người dùng, tin nhắn chat, địa chỉ email, mã đơn hàng, đường dẫn tệp tin, dữ liệu JSON nhận từ máy chủ...

Nếu không biết cách xử lý chuỗi:
- Tên người dùng gõ thừa dấu cách (`"   nguyễn văn an   "`) sẽ làm sai lệch dữ liệu khi tìm kiếm trong cơ sở dữ liệu.
- Không thể tách danh sách các mặt hàng từ chuỗi `"táo,cam,xoài"` người dùng gửi lên.
- Không thể định dạng bảng hóa đơn ngay ngắn, thẳng hàng đẹp mắt.

Trong Python, chuỗi thuộc kiểu `str`. Điểm đặc biệt nhất cần khắc cốt ghi tâm: **Chuỗi trong Python là kiểu dữ liệu BẤT BIẾN (Immutable)**. Mọi thao tác biến đổi chuỗi thực chất đều tạo ra một chuỗi mới ở vùng nhớ khác, chứ không hề làm thay đổi chuỗi ban đầu.

---

## 2. Bảng Cú Pháp & Các Phương Thức Chuỗi Phổ Biến Nhất

| Phương thức / Cú pháp | Ý nghĩa bằng lời | Ví dụ minh họa | Kết quả trả về |
| :--- | :--- | :--- | :--- |
| `s.strip()` | Cắt bỏ khoảng trắng/xuống dòng thừa ở 2 đầu | `"  xin chào  ".strip()` | `'xin chào'` |
| `s.lstrip()` / `s.rstrip()` | Cắt bỏ khoảng trắng ở đầu trái / đầu phải | `"  abc".lstrip()` | `'abc'` |
| `s.lower()` / `s.upper()` | Chuyển toàn bộ về chữ thường / chữ hoa | `"PyThon".upper()` | `'PYTHON'` |
| `s.title()` / `s.capitalize()` | Viết hoa đầu mỗi từ / viết hoa đầu câu | `"nguyen van an".title()` | `'Nguyen Van An'` |
| `s.split(sep)` | Chém chuỗi thành danh sách `list` theo dấu phân cách | `"a,b,c".split(",")` | `['a', 'b', 'c']` |
| `sep.join(list)` | Nối các phần tử của list thành 1 chuỗi hoàn chỉnh | `" - ".join(["a", "b"])` | `'a - b'` |
| `s.replace(old, new)` | Tìm và thay thế đoạn văn bản cũ bằng mới | `"gà rán".replace("gà", "bò")` | `'bò rán'` |
| `s.find(sub)` | Tìm vị trí đầu tiên của `sub`, trả về `-1` nếu không có | `"python".find("th")` | `2` |
| `s.startswith(sub)` | Kiểm tra chuỗi có bắt đầu bằng tiền tố `sub` không | `"https://".startswith("http")` | `True` |
| `s.endswith(sub)` | Kiểm tra chuỗi có kết thúc bằng hậu tố `sub` không | `"anh.png".endswith(".png")` | `True` |
| `s[start:stop:step]` | Cắt lát chuỗi (Slicing) từ `start` tới trước `stop` | `"PYTHON"[0:3]` | `'PYT'` |
| `s[::-1]` | Mẹo đảo ngược chuỗi cực nhanh | `"HELLO"[::-1]` | `'OLLEH'` |
| `r"..."` | Raw string (giữ nguyên dấu gạch chéo ngược `\`) | `r"C:\new_folder"` | `'C:\\new_folder'` |

### Sơ đồ trực quan chỉ số Index & Cắt lát (Slicing):
```text
Chỉ số dương (trái qua phải):   0    1    2    3    4    5
Ký tự trong chuỗi           :   P    Y    T    H    O    N
Chỉ số âm (phải qua trái)   :  -6   -5   -4   -3   -2   -1

- Lấy ký tự cuối cùng : s[-1]     -> 'N'
- Cắt từ đầu đến trước 3: s[:3]    -> 'PYT'
- Nhảy cóc bước 2     : s[::2]    -> 'PTO'
- Đảo ngược toàn chuỗi: s[::-1]   -> 'NOHTYP'
```

### Bảng các cờ định dạng F-String phổ biến nhất (Format Specifiers):
| Cú pháp F-String | Ý nghĩa định dạng | Ví dụ code | Kết quả hiển thị |
| :--- | :--- | :--- | :--- |
| `f"{val:.2f}"` | Làm tròn 2 số sau dấu phẩy thập phân | `f"{3.14159:.2f}"` | `'3.14'` |
| `f"{val:,}"` | Phân cách hàng nghìn bằng dấu phẩy | `f"{1500000:,}"` | `'1,500,000'` |
| `f"{val:05d}"` | Đệm số 0 ở đầu cho đủ 5 chữ số | `f"{42:05d}"` | `'00042'` |
| `f"{val:.1%}"` | Hiển thị dạng phần trăm với 1 số thập phân | `f"{0.856:.1%}"` | `'85.6%'` |
| `f"{val:>10}"` | Căn lề phải độ rộng 10 ký tự | `f"{'45,000':>10}"` | `'    45,000'` |
| `f"{val:<10}"` | Căn lề trái độ rộng 10 ký tự | `f"{'Táo':<10}"` | `'Táo       '` |
| `f"{val:^10}"` | Căn lề giữa tâm độ rộng 10 ký tự | `f"{'Sale':^10}"` | `'   Sale   '` |
| `f"{val=}"` | In cả tên biến và giá trị (dành cho Debug) | `x = 10; f"{x=}"` | `'x=10'` |

> [!TIP]
> **Mở rộng Python 3.14+ — Template Strings (`t"..."`, PEP 750):** Bên cạnh `f"..."` (trả về chuỗi `str` ngay lập tức), Python 3.14+ bổ sung **t-string** (`t"SELECT * FROM users WHERE name = {ten}"`) trả về đối tượng `string.templatelib.Template` tách biệt phần tĩnh và phần nội suy, giúp xử lý an toàn chống SQL Injection / XSS trước khi ghép thành chuỗi cuối.

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn hoàn chỉnh nằm trong tệp `06_chuoi_string_va_phuong_thuc.py`. Dưới đây là các lát cắt code tiêu biểu:

### 3.1. Làm sạch dữ liệu văn bản thô (Data Cleaning)
```python
ten_tho = "   nguyễn văn an   "
ten_sach = ten_tho.strip().title()
print(f"Trước: {ten_tho!r}")
print(f"Sau khi dọn: {ten_sach!r}")

# Tách chuỗi và ghép lại theo định dạng mới
chuoi_mon = "táo, cam, xoài, ổi"
danh_sach = [mon.strip() for mon in chuoi_mon.split(",")]
chuoi_menu = " - ".join(danh_sach)
print(f"Menu: {chuoi_menu}")
```
**Output tương ứng:**
```text
Trước: '   nguyễn văn an   '
Sau khi dọn: 'Nguyễn Văn An'
Menu: táo - cam - xoài - ổi
```

### 3.2. Căn bảng báo cáo hóa đơn bằng F-String đỉnh cao
```python
mon = "Cà phê"
gia = 45000
# Căn trái 10 ký tự cho tên món, căn phải 10 ký tự có dấu phẩy cho tiền
dong_in = f"|{mon:<10}|{gia:>10,}|"
print(dong_in)
# Debug nhanh biến và giá trị trong Python 3.8+: dùng f"{bien=}"
print(f"Gỡ lỗi: {gia=}")
```
**Output tương ứng:**
```text
|Cà phê    |    45,000|
Gỡ lỗi: gia=45000
```

### 3.3. Slicing và minh chứng chuỗi là bất biến
```python
s = "PYTHON"
print("3 ký tự đầu:", s[:3])      # PYT
print("Đảo ngược   :", s[::-1])     # NOHTYP

# CỐ TÌNH GÁN LỖI:
try:
    s[0] = "J"  # Không được phép!
except TypeError as e:
    print("Thông báo lỗi:", e)

# Cách đúng: Cắt ghép tạo chuỗi mới
s_moi = "J" + s[1:]
print("Chuỗi mới tạo ra:", s_moi)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên rằng chuỗi là bất biến, tưởng phương thức tự sửa chuỗi cũ
```python
# SAI LẦM:
ten = "nguyen van an"
ten.title() # Gọi xong vứt đó, chuỗi 'ten' vẫn không đổi!
print(ten)  # Vẫn in ra: "nguyen van an"

# CÁCH SỬA ĐÚNG: Gán kết quả trả về vào lại biến!
ten = ten.title()
print(ten)  # In ra: "Nguyen Van An"
```

### ⚠️ Bẫy 2: Dấu gạch chéo ngược `\` trong đường dẫn Windows
```python
# SAI LẦM:
path = "C:\new_project\test.txt"
# \n bị hiểu nhầm là xuống dòng (Newline), còn \t bị hiểu nhầm là ký tự Tab!

# CÁCH SỬA ĐÚNG: Dùng Raw string (thêm tiền tố r) hoặc dấu gạch chéo xuôi /
path_dung = r"C:\new_project\test.txt"
path_pathlib = "C:/new_project/test.txt"
```

### ⚠️ Bẫy 3: Nối chuỗi bằng dấu `+` trong vòng lặp lớn
Khi bạn dùng vòng lặp `for` lặp hàng triệu lần và cộng dồn chuỗi: `s += item`, mỗi lần cộng Python phải tạo hẳn một vùng nhớ mới và sao chép toàn bộ chuỗi cũ sang, dẫn tới chương trình chạy chậm khủng khiếp.
- **Cách sửa đúng**: Thêm các chuỗi con vào một `list`, sau đó kết thúc bằng `"".join(danh_sach)`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Làm sạch họ tên người dùng
Viết hàm `chuan_hoa_ho_ten(ten_raw: str) -> str` nhận vào một chuỗi họ tên bị lỗi gõ phím như `"   vũ   vĂN    hOÀNG   "` và trả về chuỗi chuẩn hóa `"Vũ Văn Hoàng"`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
def chuan_hoa_ho_ten(ten_raw: str) -> str:
    # Bước 1: split() không tham số sẽ tự động gộp và bỏ hết mọi khoảng trắng thừa
    cac_tu = ten_raw.split()
    # Bước 2: Viết hoa chữ đầu mỗi từ bằng capitalize()
    cac_tu_chuan = [tu.capitalize() for tu in cac_tu]
    # Bước 3: Nối lại bằng 1 khoảng trắng duy nhất
    return " ".join(cac_tu_chuan)

# Kiểm tra thử:
input_test = "   vũ   vĂN    hOÀNG   "
print(chuan_hoa_ho_ten(input_test))  # Output: "Vũ Văn Hoàng"
```
</details>

---

### 📝 Bài tập 2: Ẩn thông tin số điện thoại (Masking Data)
Cho một chuỗi số điện thoại Việt Nam gồm 10 chữ số, ví dụ `"0987654321"`. Hãy viết hàm `an_so_dien_thoai(sdt: str) -> str` để che giấu 4 chữ số ở giữa, chỉ hiện 3 số đầu và 3 số cuối: `"098****321"`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
def an_so_dien_thoai(sdt: str) -> str:
    sdt = sdt.strip()
    if len(sdt) < 7:
        return sdt
    # Lấy 3 số đầu, chèn '****', lấy 3 số cuối
    return f"{sdt[:3]}****{sdt[-3:]}"

print(an_so_dien_thoai("0987654321"))  # Output: 098****321
```
</details>

---

### 📝 Bài tập 3: Đếm số lượng từ và tìm từ dài nhất trong đoạn văn
Cho một câu văn tiếng Việt. Hãy đếm xem câu đó có bao nhiêu từ và tìm ra từ có độ dài ký tự lớn nhất.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
def phan_tich_cau(cau: str):
    # Loại bỏ các dấu câu cơ bản nếu có
    for dau in [".", ",", "!", "?", ";"]:
        cau = cau.replace(dau, "")
    cac_tu = cau.split()
    tong_tu = len(cac_tu)
    # Tìm từ dài nhất dựa vào độ dài len
    tu_dai_nhat = max(cac_tu, key=len) if cac_tu else ""
    return tong_tu, tu_dai_nhat

cau_mau = "Học lập trình Python hiện đại cùng Antigravity thật là thú vị!"
so_tu, tu_max = phan_tich_cau(cau_mau)
print(f"Tổng số từ: {so_tu}")          # 12
print(f"Từ dài nhất: '{tu_max}' ({len(tu_max)} ký tự)") # 'Antigravity' (11 ký tự)
```
</details>


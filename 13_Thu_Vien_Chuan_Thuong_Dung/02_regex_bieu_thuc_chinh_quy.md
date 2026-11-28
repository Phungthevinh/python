# 🎯 BÀI 02: REGEX - BIỂU THỨC CHÍNH QUY (REGULAR EXPRESSIONS) TRONG PYTHON

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình là **một cảnh sát điều tra đang tìm kiếm manh mối trong một cuốn sổ ghi chép dày 1000 trang**. Bạn không biết chính xác số điện thoại của kẻ gian là gì, bạn chỉ biết hắn dùng số có dạng: *bắt đầu bằng 09, có đúng 10 chữ số, và nằm sau chữ "Alo"*. Nếu tìm bằng mắt thường hoặc dùng hàm chuỗi cơ bản (`str.find`) thì sẽ vô cùng tuyệt vọng. Nhưng với chiếc kính lúp ma thuật **Regex**, bạn chỉ cần đưa vào chiếc khuôn hình học `r"09\d{8}"`, toàn bộ số điện thoại thỏa mãn sẽ tự động sáng rực lên!

---

## 1. Khái Niệm Là Gì & Tại Sao Lập Trình Viên Bắt Buộc Phải Biết Regex?

Trong xử lý dữ liệu thực tế:
- Kiểm tra xem người dùng có gõ đúng định dạng Email hay không (`ten@mien.com`).
- Lọc ra toàn bộ địa chỉ trang web (`https://...`), mã số thuế, số căn cước công dân trong file văn bản Word/PDF.
- Che giấu thông tin nhạy cảm (thay toàn bộ số thẻ tín dụng thành `****`).
- Trích xuất năm-tháng-ngày từ văn bản thô.

Mô-đun `re` là thư viện chuẩn tích hợp sẵn trong Python, chuyên cung cấp các cỗ máy khớp mẫu Regex cực mạnh.

---

## 2. Bảng Ký Tự Đại Diện & Các Hàm Xử Lý Trong Module `re`

### Bảng ký tự đại diện cốt lõi (Cheat Sheet):
| Ký tự | Ý nghĩa | Ví dụ | Khớp với |
| :--- | :--- | :--- | :--- |
| `\d` | Một chữ số bất kỳ (`0-9`) | `\d\d` | `42`, `99` |
| `\D` | Ký tự KHÔNG phải là số | `\D+` | `abc` |
| `\w` | Chữ cái, chữ số hoặc dấu gạch dưới `_` | `\w+` | `user_01` |
| `\s` | Khoảng trắng, dấu tab hoặc xuống dòng | `\s+` | ` ` |
| `.` | Bất kỳ ký tự nào (trừ dấu xuống dòng `\n`) | `a.c` | `abc`, `a-c`, `a9c` |
| `^` / `$` | Bắt đầu chuỗi / Kết thúc chuỗi | `^09\d{8}$` | Khớp trọn vẹn số điện thoại |
| `+` / `*` / `?` | 1 hoặc nhiều lần / 0 hoặc nhiều lần / 0 hoặc 1 lần | `\d+` | Tìm cụm số có ít nhất 1 chữ số |
| `{n}` / `{min,max}` | Lặp lại đúng `n` lần / từ `min` đến `max` lần | `\d{4}` | Khớp năm 4 chữ số: `2026` |
| `[abc]` / `[0-9]` | Tập hợp ký tự: chỉ khớp 1 trong các ký tự bên trong | `[A-Z]` | Khớp 1 chữ hoa bất kỳ |
| `(?P<name>...)` | Đặt tên cho nhóm bắt dữ liệu (Named group) | `(?P<nam>\d{4})` | Truy xuất qua `m.group("nam")` |

### Bảng so sánh các hàm trong module `re`:
| Hàm | Hành vi | Kết quả trả về |
| :--- | :--- | :--- |
| `re.search(pat, s)` | Quét toàn bộ chuỗi tìm vị trí xuất hiện ĐẦU TIÊN | Đối tượng `Match` hoặc `None` |
| `re.match(pat, s)` | Chỉ kiểm tra ngay từ KÝ TỰ ĐẦU TIÊN của chuỗi | `Match` hoặc `None` |
| `re.fullmatch(pat, s)` | Bắt buộc TOÀN BỘ chuỗi phải khớp trọn vẹn với mẫu | Dùng nhiều nhất để kiểm tra tính hợp lệ (Validation) |
| `re.findall(pat, s)` | Tìm TẤT CẢ các đoạn khớp | Danh sách `list` các chuỗi |
| `re.sub(pat, repl, s)` | Tìm và thay thế tất cả các đoạn khớp bằng `repl` | Chuỗi `str` mới đã được thay thế |

### 📋 Bảng tra cứu các mẫu Regex thực chiến phổ biến (Common Patterns Cheatsheet):
| Mục đích | Mẫu Regex chuẩn (Raw String) | Ví dụ chuỗi khớp | Ghi chú thực tế |
| :--- | :--- | :--- | :--- |
| **Email** | `r"^[\w\.-]+@[\w\.-]+\.\w+$"` | `user.name_01@gmail.com` | Chấp nhận chữ, số, chấm, gạch dưới |
| **SĐT Việt Nam** | `r"^(?:0|\+84)(?:3|5|7|8|9)\d{8}$"` | `0912345678`, `+84987654321` | Đầu số 10 chữ số chuẩn nhà mạng VN |
| **Ngày (YYYY-MM-DD)**| `r"^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$"` | `2026-11-20` | Chỉ kiểm tra hình thức (vẫn khớp `2026-02-31`); kiểm tra ngày thật bằng `date.fromisoformat()` |
| **IPv4 Address** | `r"^(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)$"` | `192.168.1.1` | Khớp từng octet từ 0 đến 255 |
| **URL Web (HTTP/S)** | `r"^https?://[a-zA-Z0-9.-]+(?::\d+)?(?:/[^\s]*)?$"` | `https://python.org/doc` | Hỗ trợ cổng port tùy chọn |
| **Slug URL (SEO)** | `r"^[a-z0-9]+(?:-[a-z0-9]+)*$"` | `hoc-lap-trinh-python-315` | Chữ thường nối nhau bằng gạch ngang |
| **Mã màu Hex CSS** | `r"^#(?:[0-9a-fA-F]{3}){1,2}$"` | `#FFF`, `#1a2b3c` | Hỗ trợ mã màu 3 ký tự hoặc 6 ký tự |
| **Username hợp lệ** | `r"^[a-zA-Z0-9_]{3,20}$"` | `coder_pro_99` | Từ 3-20 ký tự, không chứa ký tự lạ |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm tại `02_regex_bieu_thuc_chinh_quy.py`.

### 3.1. Phân biệt cạm bẫy Tham Lam (Greedy) và Lười Biếng (Lazy)
```python
import re

html = "<b>Đoạn 1</b> và <b>Đoạn 2</b>"

# MẶC ĐỊNH LÀ THAM LAM (.*): Nuốt chửng từ <b> đầu tiên tới </b> cuối cùng!
tham_lam = re.findall(r"<b>.*</b>", html)
print("Tham lam   :", tham_lam)

# LƯỜI BIẾNG (.*?): Thêm dấu '?' để dừng lại ngay khi gặp </b> đầu tiên!
luoi_bieng = re.findall(r"<b>.*?</b>", html)
print("Lười biếng :", luoi_bieng)
```
**Output tương ứng:**
```text
Tham lam   : ['<b>Đoạn 1</b> và <b>Đoạn 2</b>']
Lười biếng : ['<b>Đoạn 1</b>', '<b>Đoạn 2</b>']
```

### 3.2. Trích xuất thông tin ngày tháng bằng Nhóm có tên (Named Groups)
```python
import re

text = "Đơn hàng hoàn tất lúc 2026-11-20 vào lúc 14:30"
mau = r"(?P<nam>\d{4})-(?P<thang>\d{2})-(?P<ngay>\d{2})"

m = re.search(mau, text)
if m:
    thong_tin = m.groupdict()
    print("Từ điển trích xuất:", thong_tin)
    print(f"Ngày {thong_tin['ngay']} tháng {thong_tin['thang']} năm {thong_tin['nam']}")
```
**Output tương ứng:**
```text
Từ điển trích xuất: {'nam': '2026', 'thang': '11', 'ngay': '20'}
Ngày 20 tháng 11 năm 2026
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên dùng Raw String `r"..."` dẫn tới lỗi thoát ký tự `\`
```python
# ❌ LỖI DỄ MẮC:
pattern = "\bword\b" # \b bị Python hiểu là ký tự Backspace!

# ✅ CÁCH VIẾT BẮT BUỘC TRONG REGEX: Luôn thêm tiền tố 'r'
pattern = r"\bword\b" # Giữ nguyên dấu \b cho Regex hiểu là biên từ
```

### ⚠️ Bẫy 2: Nhầm lẫn giữa `re.match` và `re.search`
Nhiều bạn viết `re.match(r"\d+", "Giá: 100k")` và tự hỏi tại sao không tìm thấy gì (`None`). Vì `re.match` chỉ kiểm tra ngay từ đầu chuỗi (chữ "G"), trong khi số 100 nằm ở giữa! Nếu muốn tìm ở mọi ngóc ngách, hãy dùng `re.search()`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Trích xuất tất cả thẻ Hashtag trong bài đăng mạng xã hội
Cho một bài đăng mạng xã hội: `"Hôm nay học #Python315 và làm quen với #AI_Coding thật là #tuyet_voi!"`. Hãy dùng Regex để lấy ra danh sách các hashtag: `['#Python315', '#AI_Coding', '#tuyet_voi']`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import re

bai_dang = "Hôm nay học #Python315 và làm quen với #AI_Coding thật là #tuyet_voi!"
# Mẫu: Bắt đầu bằng dấu # theo sau bởi 1 hoặc nhiều ký tự chữ/số/gạch dưới (\w+)
cac_hashtag = re.findall(r"#\w+", bai_dang)
print("Danh sách hashtag:", cac_hashtag)
# Output: ['#Python315', '#AI_Coding', '#tuyet_voi']
```
</details>

---

### 📝 Bài tập 2: Ẩn số thẻ ngân hàng (Data Masking)
Cho một văn bản chứa số thẻ tín dụng 16 chữ số: `"Khách thanh toán qua thẻ 4111-2222-3333-4444 lúc 10h"`. Hãy dùng `re.sub()` để thay thế 8 chữ số ở giữa thành `****-****`, giữ nguyên 4 số đầu và 4 số cuối: `"4111-****-****-4444"`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import re

cau_chuyen = "Khách thanh toán qua thẻ 4111-2222-3333-4444 lúc 10h"
# Dùng bắt nhóm: (\d{4})- cụm giữa -(\d{4})
mau_the = r"(\d{4})-\d{4}-\d{4}-(\d{4})"

# Dùng \1 và \2 để gọi lại nhóm thứ nhất và nhóm thứ hai
ket_qua = re.sub(mau_the, r"\1-****-****-\2", cau_chuyen)
print(ket_qua)
# Output: Khách thanh toán qua thẻ 4111-****-****-4444 lúc 10h
```
</details>

---

### 📝 Bài tập 3: Xác thực mật khẩu mạnh (Password Validation)
Viết hàm `kiem_tra_mat_khau(mat_khau: str) -> bool` kiểm tra mật khẩu có đủ độ an toàn hay không:
1. Độ dài tối thiểu 8 ký tự.
2. Chứa ít nhất 1 chữ thường (`[a-z]`).
3. Chứa ít nhất 1 chữ hoa (`[A-Z]`).
4. Chứa ít nhất 1 chữ số (`[0-9]`).
5. Chứa ít nhất 1 ký tự đặc biệt (`[!@#$%^&*()]`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import re

def kiem_tra_mat_khau(mk: str) -> bool:
    if len(mk) < 8:
        return False
    # Kiểm tra từng tiêu chí độc lập bằng re.search
    co_chu_thuong = bool(re.search(r"[a-z]", mk))
    co_chu_hoa    = bool(re.search(r"[A-Z]", mk))
    co_so         = bool(re.search(r"[0-9]", mk))
    co_ky_tu_dac_biet = bool(re.search(r"[!@#$%^&*()]", mk))

    return co_chu_thuong and co_chu_hoa and co_so and co_ky_tu_dac_biet

# Thử nghiệm:
print(kiem_tra_mat_khau("MatKhau123!")) # True
print(kiem_tra_mat_khau("matkhau123"))  # False (thiếu chữ hoa, ký tự đặc biệt)
```
</details>


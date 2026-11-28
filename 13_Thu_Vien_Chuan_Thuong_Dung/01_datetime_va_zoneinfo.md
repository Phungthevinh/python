# 🕒 BÀI 01: NGÀY GIỜ VỚI `datetime` VÀ MÚI GIỜ `zoneinfo`

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Lại Cần Nó?

Hãy tưởng tượng bạn có **một cuốn lịch để bàn và một chiếc đồng hồ treo tường**:
- **Cuốn lịch** cho bạn biết "hôm nay là ngày mấy, tháng mấy, năm nào" → trong Python gọi là **`date`**.
- **Chiếc đồng hồ** cho bạn biết "bây giờ mấy giờ, mấy phút, mấy giây" → gọi là **`time`**.
- **Lịch + đồng hồ gộp lại** (ví dụ: "10/01/2026 lúc 14:30:45") → gọi là **`datetime`**.
- **Khoảng cách giữa hai mốc** (ví dụ: "3 ngày", "90 phút") → gọi là **`timedelta`** (delta = chênh lệch). Giống như bạn hỏi "từ nhà tới trường mất bao lâu?" – câu trả lời là một *khoảng*, không phải một *mốc*.

Tất cả nằm trong module **`datetime`** có sẵn của Python (không cần cài thêm).

**Tại sao cần?** Gần như app nào cũng đụng tới thời gian:
- Tính tuổi từ ngày sinh, đếm ngược đến Tết.
- Ghi "giờ đặt hàng" vào hóa đơn.
- Sắp xếp bài viết mới nhất lên đầu.
- Nhận chuỗi `"25/12/2026"` từ người dùng và biến nó thành ngày thật để so sánh.

> 🧠 **Ẩn dụ múi giờ:** Cùng một khoảnh khắc, ở Hà Nội là 20:00 thì ở London mới 13:00. Giống như **cùng một trận bóng đá** nhưng mỗi nước chiếu vào một giờ khác nhau trên TV. Muốn máy tính không nhầm, ta phải *gắn thêm nhãn múi giờ* cho giờ đó. Module **`zoneinfo`** là cuốn "danh bạ múi giờ" của cả thế giới.

---

## 🛠️ 2. Cú Pháp & Cách Dùng

### 2.1. Tạo các "viên gạch" ngày giờ
```python
from datetime import date, time, datetime, timedelta, timezone

d  = date(2026, 1, 10)                 # năm, tháng, ngày
t  = time(14, 30, 45)                  # giờ, phút, giây
dt = datetime(2026, 1, 10, 14, 30, 45) # đủ cả ngày lẫn giờ

print(dt.year, dt.month, dt.day)       # lấy từng phần
print(dt.weekday())                    # 0=Thứ Hai ... 6=Chủ Nhật
```
Muốn lấy thời điểm hiện tại: `datetime.now()` (giờ máy) hoặc `datetime.now(timezone.utc)` (khuyến nghị cho server/database — **không dùng** `datetime.utcnow()` vì đã bị deprecated từ Python 3.12). Trong bài này ta dùng ngày cố định để ví dụ ra kết quả giống nhau mỗi lần chạy.

### 2.2. Cộng trừ với `timedelta`
```python
dt + timedelta(days=3)      # 3 ngày sau
dt - timedelta(hours=2)     # 2 giờ trước
date(2026, 12, 25) - date(2026, 1, 10)   # trừ 2 ngày => timedelta
```
`timedelta` nhận: `days`, `hours`, `minutes`, `seconds`, `weeks`. Không có `months` hay `years` (vì tháng dài ngắn khác nhau!).

### 2.3. Chuyển đổi ngày ⇄ chữ
| Hàm | Chiều chuyển | Nhớ mẹo |
|---|---|---|
| `strftime(khuôn)` | ngày → chữ | **f** = *format* (định dạng) |
| `strptime(chữ, khuôn)` | chữ → ngày | **p** = *parse* (phân tích) |

Các ký hiệu khuôn hay dùng:

| Ký hiệu | Ý nghĩa | Ví dụ |
|---|---|---|
| `%d` | ngày 2 chữ số | `10` |
| `%m` | tháng 2 chữ số | `01` |
| `%Y` | năm 4 chữ số | `2026` |
| `%H` | giờ 24h | `14` |
| `%M` | phút | `30` |
| `%S` | giây | `45` |
| `%Z` | tên múi giờ | `EST` |

### 2.4. Múi giờ & Chuyển đổi qua lại giữa các múi giờ quốc tế
```python
from zoneinfo import ZoneInfo
vn = ZoneInfo("Asia/Ho_Chi_Minh")
ny = ZoneInfo("America/New_York")
tokyo = ZoneInfo("Asia/Tokyo")

# 1. Tạo mốc giờ có nhãn múi giờ (Aware Datetime)
luc_vn = datetime(2026, 1, 10, 20, 0, tzinfo=vn)   # 20:00 tối tại Hà Nội

# 2. Chuyển đổi sang các múi giờ khác bằng .astimezone()
luc_utc = luc_vn.astimezone(timezone.utc)          # 13:00 chiều UTC
luc_ny = luc_vn.astimezone(ny)                     # 08:00 sáng New York
luc_tokyo = luc_vn.astimezone(tokyo)               # 22:00 đêm Tokyo
```
- `tzinfo=` gắn nhãn múi giờ ban đầu cho đối tượng ngày giờ.
- `astimezone(...)` **chuyển đổi** sang múi giờ khác (cùng một khoảnh khắc trên trái đất, nhưng mặt đồng hồ ở từng quốc gia hiển thị khác nhau).

| Khái niệm | Đặc điểm | Ví dụ | Nguy cơ |
| :--- | :--- | :--- | :--- |
| **Naive datetime** (Ngây thơ) | Không có thông tin múi giờ (`tzinfo=None`) | `datetime(2026, 1, 10, 20, 0)` | Dễ gây nhầm lẫn khi người dùng ở nước khác |
| **Aware datetime** (Tỉnh táo) | Có thông tin múi giờ chuẩn xác | `datetime(2026, 1, 10, 20, 0, tzinfo=vn)` | So sánh, chuyển đổi an toàn trên toàn cầu |

### 2.5. Timestamp
Timestamp là **số giây kể từ 00:00:00 ngày 01/01/1970 (UTC)**. Máy tính rất thích con số này vì dễ lưu, dễ so sánh.
```python
dt.timestamp()                                   # ngày -> số giây
datetime.fromtimestamp(1767225600, tz=timezone.utc)  # số giây -> ngày
```

### 2.6. Windows & gói `tzdata`
Linux/Mac có sẵn "danh bạ múi giờ" trong hệ điều hành. **Windows thì không**, nên `ZoneInfo("Asia/Ho_Chi_Minh")` có thể báo `ZoneInfoNotFoundError`. Cách xử lý:
1. Cài gói dữ liệu: `pip install tzdata` (khuyến nghị), hoặc
2. Bắt lỗi và dùng múi giờ cố định UTC+7 (Việt Nam không đổi giờ mùa hè nên cách này vẫn đúng):
```python
try:
    VN_TZ = ZoneInfo("Asia/Ho_Chi_Minh")
except ZoneInfoNotFoundError:
    VN_TZ = timezone(timedelta(hours=7))
```

---

## 📥📤 3. Ví Dụ Thực Tế Minh Họa Đầy Đủ

Chương trình dưới đây (rút gọn từ file `01_datetime_va_zoneinfo.py`) làm lần lượt: tạo ngày giờ, cộng trừ, định dạng, tính tuổi, đếm ngược, đổi múi giờ, timestamp.

```python
from datetime import date, datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
    try:
        VN_TZ = ZoneInfo("Asia/Ho_Chi_Minh")
    except ZoneInfoNotFoundError:
        VN_TZ = timezone(timedelta(hours=7))
except ImportError:
    VN_TZ = timezone(timedelta(hours=7))

# --- INPUT ---
dt = datetime(2026, 1, 10, 14, 30, 45)
ngay_sinh = date(2003, 9, 15)
hom_nay = date(2026, 1, 10)
tet = date(2026, 2, 17)

# --- XỬ LÝ ---
print("Sau 3 ngày  :", dt + timedelta(days=3))
print("Trước 2 giờ :", dt - timedelta(hours=2))
print("Định dạng   :", dt.strftime("%d/%m/%Y %H:%M:%S"))
print("ISO         :", dt.isoformat())
print("Chữ -> ngày :", repr(datetime.strptime("25/12/2026 08:15", "%d/%m/%Y %H:%M")))

tuoi = hom_nay.year - ngay_sinh.year
if (hom_nay.month, hom_nay.day) < (ngay_sinh.month, ngay_sinh.day):
    tuoi -= 1
print("Tuổi        :", tuoi)
print("Đến Tết còn :", (tet - hom_nay).days, "ngày")

luc_vn = datetime(2026, 1, 10, 20, 0, tzinfo=VN_TZ)
print("20:00 VN    :", luc_vn.isoformat())
print("Sang UTC    :", luc_vn.astimezone(timezone.utc).isoformat())
print("Timestamp   :", datetime.fromtimestamp(1767225600, tz=timezone.utc))
```

### Kết quả hiển thị trên màn hình:
```text
Sau 3 ngày  : 2026-01-13 14:30:45
Trước 2 giờ : 2026-01-10 12:30:45
Định dạng   : 10/01/2026 14:30:45
ISO         : 2026-01-10T14:30:45
Chữ -> ngày : datetime.datetime(2026, 12, 25, 8, 15)
Tuổi        : 22
Đến Tết còn : 38 ngày
20:00 VN    : 2026-01-10T20:00:00+07:00
Sang UTC    : 2026-01-10T13:00:00+00:00
Timestamp   : 2026-01-01 00:00:00+00:00
```

### Giải thích từng bước
1. `dt + timedelta(days=3)` → 10/01 cộng 3 = 13/01, **giờ giữ nguyên** 14:30:45.
2. `strftime("%d/%m/%Y ...")` → biến ngày thành chữ đúng kiểu Việt Nam (ngày/tháng/năm). Python mặc định in kiểu `2026-01-10` (năm trước) nên ta phải tự đặt khuôn.
3. **Tính tuổi:** lấy năm nay trừ năm sinh = 23, nhưng sinh nhật 15/09 *chưa tới* (hôm nay mới 10/01) nên trừ 1 → **22**. So sánh cặp `(tháng, ngày)` là mẹo gọn nhất.
4. **Đếm ngược:** trừ hai `date` ra `timedelta`, lấy `.days` → 38 ngày.
5. **Đổi múi giờ:** 20:00 +07:00 trừ 7 tiếng → 13:00 UTC.
6. **Timestamp 1767225600** đúng bằng 00:00 ngày 01/01/2026 UTC.

### Kết quả thêm khi chạy file `.py`
```text
  * Thứ trong tuần (0=Thứ Hai): 5          # 10/01/2026 là Thứ Bảy
  * 10/01 -> 25/12 cách nhau: 349 ngày
  * 90 phút = 1:30:00
  * Sai khuôn -> ValueError: time data '2026-12-25' does not match format '%d/%m/%Y'
  * hom_nay < tet ? True
  * 1970-01-01 00:00:01 UTC -> timestamp = 1.0
  * Cùng mốc đó ở Việt Nam   = 01/01/2026 07:00
```

> [!NOTE]
> **Về dòng "Nguồn múi giờ đang dùng":** nếu máy đã có `tzdata` sẽ in `zoneinfo Asia/Ho_Chi_Minh` và dòng New York sẽ in `2026-01-10 08:00 EST`. Nếu máy Windows chưa cài, file `.py` in `fallback timezone(timedelta(hours=7))` và `(Máy chưa có tzdata nên bỏ qua New York)`. Các giờ Việt Nam / UTC vẫn y hệt nhau ở cả hai trường hợp.

---

## ⚠️ 4. Cạm Bẫy Người Mới Hay Gặp Nhất

> [!WARNING]
> **Cạm bẫy 1: Trộn "naive" với "aware"**
> - *Naive* = giờ **không nhãn múi giờ** (như tờ giấy ghi "20:00" mà không nói ở đâu).
> - *Aware* = giờ **có nhãn múi giờ** ("20:00 tại Việt Nam").
> ```python
> naive = datetime(2026, 1, 10, 20, 0)
> aware = datetime(2026, 1, 10, 20, 0, tzinfo=VN_TZ)
> naive < aware     # ❌ LỖI
> ```
> Thông báo thật: `TypeError: can't compare offset-naive and offset-aware datetimes`
> **Cách sửa:** gắn nhãn cho cái naive: `naive.replace(tzinfo=VN_TZ)` rồi mới so sánh (kết quả `== aware` là `True`). Quy tắc vàng: **trong một chương trình, chọn một kiểu và dùng nhất quán**; lưu trữ nên dùng aware UTC, hiển thị mới đổi sang giờ địa phương.

> [!WARNING]
> **Cạm bẫy 2: Sai khuôn `strptime`**
> ```python
> datetime.strptime("2026-12-25", "%d/%m/%Y")   # ❌
> ```
> Thông báo thật: `ValueError: time data '2026-12-25' does not match format '%d/%m/%Y'`
> **Cách sửa:** khuôn phải khớp *từng ký tự* với chuỗi: dùng `"%Y-%m-%d"` cho chuỗi kiểu `2026-12-25`. Lưu ý `%d` nhận `5` hoặc `05`, nhưng `%d` không nhận `32`.

> [!WARNING]
> **Cạm bẫy 3: Windows báo không tìm thấy múi giờ**
> ```python
> ZoneInfo("Asia/Ho_Chi_Minh")   # ❌ trên Windows chưa cài tzdata
> ```
> Thông báo thật: `zoneinfo._common.ZoneInfoNotFoundError: 'No time zone found with key Asia/Ho_Chi_Minh'`
> **Cách sửa:** `pip install tzdata`, hoặc bắt `ZoneInfoNotFoundError` và dùng `timezone(timedelta(hours=7))`.

> [!WARNING]
> **Cạm bẫy 4: Tưởng `tzinfo=` tự đổi giờ**
> `datetime(2026,1,10,20,0, tzinfo=VN_TZ)` chỉ **dán nhãn** "đây là giờ VN", không dịch giờ. Muốn **đổi** sang múi giờ khác phải dùng `.astimezone(...)`.

> [!NOTE]
> **Cạm bẫy 5: `timedelta` không có tháng/năm**
> `timedelta(months=1)` → `TypeError: 'months' is an invalid keyword argument for __new__()`. Muốn cộng tháng, hãy tự tính (ví dụ dùng `replace(month=...)` có kiểm tra) hoặc dùng thư viện ngoài như `dateutil`.

> [!NOTE]
> **Cạm bẫy 6: Ngày không tồn tại**
> `date(2026, 2, 30)` → `ValueError: day is out of range for month`. Năm nhuận cũng vậy: `date(2026, 2, 29)` lỗi, còn `date(2028, 2, 29)` hợp lệ.

> [!NOTE]
> **Cạm bẫy 7: Nhầm thứ tự ngày/tháng**
> `"03/04/2026"` là 3 tháng 4 (Việt Nam) hay 4 tháng 3 (Mỹ)? Luôn ghi rõ khuôn `%d/%m/%Y`, và khi lưu trữ nên dùng chuẩn ISO `2026-04-03`, ai đọc cũng hiểu như nhau.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Bài 1: Đếm ngược
Hôm nay là `2026-01-10`. Hãy in số ngày còn lại đến ngày Quốc khánh `2026-09-02`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from datetime import date

hom_nay = date(2026, 1, 10)
quoc_khanh = date(2026, 9, 2)
con_lai = (quoc_khanh - hom_nay).days
print(f"Còn {con_lai} ngày đến Quốc khánh")
```
Kết quả:
```text
Còn 235 ngày đến Quốc khánh
```
</details>

### Bài 2: Đổi định dạng chuỗi
Cho chuỗi `"2026-03-08"`. Hãy đổi nó thành `"08/03/2026"`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from datetime import datetime

chu = "2026-03-08"
ngay = datetime.strptime(chu, "%Y-%m-%d")   # chữ -> ngày
print(ngay.strftime("%d/%m/%Y"))            # ngày -> chữ
```
Kết quả:
```text
08/03/2026
```
</details>

### Bài 3: Họp online giữa hai nước
Cuộc họp bắt đầu lúc `09:00` ngày `2026-01-10` theo giờ UTC. Hỏi mấy giờ theo giờ Việt Nam (UTC+7)?

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from datetime import datetime, timedelta, timezone

hop_utc = datetime(2026, 1, 10, 9, 0, tzinfo=timezone.utc)
vn = timezone(timedelta(hours=7))
print(hop_utc.astimezone(vn).strftime("%H:%M %d/%m/%Y"))
```
Kết quả:
```text
16:00 10/01/2026
```
</details>

### Bài 4: Tuổi theo ngày sinh (nâng cao)
Viết hàm `tinh_tuoi(ngay_sinh, hom_nay)`. Thử với sinh `2000-02-29`, hôm nay `2026-02-28` và `2026-03-01`.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
from datetime import date

def tinh_tuoi(ngay_sinh, hom_nay):
    tuoi = hom_nay.year - ngay_sinh.year
    if (hom_nay.month, hom_nay.day) < (ngay_sinh.month, ngay_sinh.day):
        tuoi -= 1
    return tuoi

sinh = date(2000, 2, 29)
print(tinh_tuoi(sinh, date(2026, 2, 28)))
print(tinh_tuoi(sinh, date(2026, 3, 1)))
```
Kết quả:
```text
25
26
```
Giải thích: ngày 28/02 so với cặp (2, 29) vẫn nhỏ hơn nên chưa đủ tuổi; sang 01/03 thì đủ.
</details>

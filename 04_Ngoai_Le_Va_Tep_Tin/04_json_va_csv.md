# 📦 BÀI 04: LÀM VIỆC VỚI JSON VÀ CSV

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Lại Cần Nó?

Hãy tưởng tượng bạn gửi hàng đi nước ngoài. Bạn không thể gửi cả cái tủ lạnh nguyên khối – bạn phải **đóng gói** vào thùng theo quy cách chung, để bên kia **mở thùng** ra dùng lại được. Dữ liệu trong chương trình cũng vậy: các `dict`, `list` chỉ sống trong bộ nhớ, tắt chương trình là mất. Muốn **lưu lại** hoặc **gửi cho chương trình khác**, ta phải đóng gói chúng thành chữ.

- **JSON** (đọc là "gây-sơn"): giống một **cuốn sổ có ngăn nắp**. Có ngăn lồng ngăn (dict trong list, list trong dict). Rất hợp để lưu cấu hình, dữ liệu từ web/API.
- **CSV** (Comma-Separated Values): giống một **bảng điểm kẻ ô** – mỗi dòng là một người, mỗi cột cách nhau bởi dấu phẩy. Excel mở được ngay. Hợp với dữ liệu dạng bảng phẳng.

| Từ khóa | Ý nghĩa đời thường |
|---|---|
| `json.dumps` | **d**ump **s**tring – đóng gói thành một **chuỗi chữ** |
| `json.loads` | **l**oad **s**tring – mở gói từ **chuỗi chữ** |
| `json.dump` | đóng gói và **ghi thẳng vào tệp** |
| `json.load` | **đọc từ tệp** rồi mở gói |

> Mẹo nhớ: có chữ **s** = "string" (chuỗi, nằm trong bộ nhớ); không có **s** = làm việc với **file**.

Ghép tương ứng giữa Python và JSON:

| Python | JSON |
|---|---|
| `dict` | object `{}` |
| `list`, `tuple` | array `[]` |
| `str` | string |
| `int`, `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

---

## 🛠️ 2. Cú Pháp & Cách Dùng

### 2.1. JSON dạng chuỗi
```python
import json

chuoi = json.dumps(du_lieu, ensure_ascii=False, indent=2)  # Python -> chuỗi
du_lieu = json.loads(chuoi)                                # chuỗi -> Python
```
- `ensure_ascii=False`: **giữ nguyên chữ có dấu**. Nếu quên, "Lê" sẽ thành `L\u00ea` (đúng nhưng người đọc không hiểu).
- `indent=2`: xuống dòng, thụt 2 khoảng trắng cho **dễ nhìn**.

### 2.2. JSON dạng tệp
```python
with open("a.json", "w", encoding="utf-8") as f:
    json.dump(du_lieu, f, ensure_ascii=False, indent=2)

with open("a.json", "r", encoding="utf-8") as f:
    du_lieu = json.load(f)
```
Luôn nên ghi rõ `encoding="utf-8"` để tương thích mọi phiên bản Python (từ **Python 3.15 / PEP 686**, UTF-8 đã là mặc định toàn cục trên cả Windows, nhưng ghi tường minh giúp code chạy an toàn cả trên Python 3.12–3.14).

### 2.3. CSV bằng list: `csv.writer` / `csv.reader`
```python
import csv

with open("a.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["ten", "diem"], ["An", 9]])

with open("a.csv", "r", newline="", encoding="utf-8") as f:
    for hang in csv.reader(f):
        print(hang)            # mỗi hàng là một list chuỗi
```

### 2.4. CSV bằng dict: `csv.DictWriter` / `csv.DictReader`
```python
with open("a.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["ma", "ten"])
    w.writeheader()
    w.writerow({"ma": "SP01", "ten": "Trà đào"})

with open("a.csv", newline="", encoding="utf-8-sig") as f:
    for hang in csv.DictReader(f):
        print(hang["ten"])     # truy cập theo tên cột, không cần nhớ vị trí
```

### 2.5. Vì sao `newline=""`?
Module `csv` tự lo việc xuống dòng. Nếu bạn không tắt cơ chế xuống dòng của `open`, trên Windows có thể sinh ra **dòng trống thừa** giữa các hàng, hoặc hiểu sai dữ liệu có chứa xuống dòng trong ô. Quy tắc đơn giản: **mở file CSV luôn kèm `newline=""`**.

### 2.6. `utf-8` hay `utf-8-sig`?
`utf-8-sig` thêm 3 byte "chữ ký" (BOM) đầu file. **Excel** trên Windows cần chữ ký này để biết file là UTF-8; nếu không, tiếng Việt thành `Ã¡`, `á»...`. Khi **đọc** file có BOM bằng `utf-8-sig` thì BOM bị bỏ đi tự động. Dùng `utf-8` thường nếu file chỉ dành cho chương trình/Linux.

### 2.7. Dùng `tempfile` để thử an toàn
```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:    # tạo thư mục nháp
    p = Path(tmp) / "thu.json"
    ...                                        # ra khỏi with là tự xóa sạch
```
Giống như bạn mượn bàn nháp: dùng xong, dọn đi, không để lại rác.

### 2.8. Tuần tự hóa kiểu dữ liệu nâng cao trong JSON (`default=str` / `JSONEncoder`)
JSON gốc chỉ hiểu các kiểu cơ bản (`dict`, `list`, `str`, `int`, `float`, `bool`, `None`). Nếu bạn cố tình nhét `datetime`, `set`, hay một đối tượng Class vào JSON, Python sẽ ném lỗi:
`TypeError: Object of type datetime is not JSON serializable`!

**Giải pháp đơn giản và hiệu quả nhất:**
Dùng tham số `default=str` hoặc truyền một hàm xử lý kiểu tùy biến:
```python
from datetime import datetime
import json

du_lieu = {
    "su_kien": "Khai giảng Python 3.15",
    "thoi_gian": datetime(2026, 11, 20, 19, 30),
    "tags": {"python", "ai", "backend"}
}

# default=str sẽ tự động biến datetime hoặc set thành chuỗi:
chuoi_json = json.dumps(du_lieu, default=str, ensure_ascii=False, indent=2)
print(chuoi_json)
```

### 2.9. Dấu phân cách CSV tùy biến (`delimiter=';'`) và `csv.Sniffer`
Tại Việt Nam và châu Âu, người ta dùng dấu phẩy `,` làm dấu thập phân của số (`10,5 kg`). Vì vậy, phần mềm Excel tại các khu vực này thường xuất file CSV với dấu chấm phẩy `;` thay vì dấu phẩy `,`!
```python
# Ghi và đọc file CSV ngăn cách bằng dấu chấm phẩy ';'
with open("du_lieu_vn.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Mã", "Tên", "Giá"])
    writer.writerow(["SP01", "Cà phê", "25,000"])

# Tự động nhận diện dấu phân cách bằng csv.Sniffer:
with open("du_lieu_vn.csv", "r", newline="", encoding="utf-8-sig") as f:
    sample = f.read(1024)
    f.seek(0)
    dialect = csv.Sniffer().sniff(sample)
    reader = csv.reader(f, dialect)
    for hang in reader:
        print(hang)
```

---

## 📥📤 3. Ví Dụ Thực Tế Minh Họa Đầy Đủ

### Ví dụ A – `dumps` / `loads`

**INPUT**
```python
import json
hoc_vien = {"ten": "Lê Bảo Ngọc", "tuoi": 23, "da_tot_nghiep": False,
            "diem": [8.5, 9.0], "ghi_chu": None}

print(json.dumps(hoc_vien))
print(json.dumps(hoc_vien, ensure_ascii=False))
print(json.dumps(hoc_vien, ensure_ascii=False, indent=2))

du_lieu = json.loads('{"ten": "Trần An", "tuoi": 30, "co_xe": true, "vo": null}')
print(du_lieu, type(du_lieu).__name__)
```

**OUTPUT**
```text
{"ten": "L\u00ea B\u1ea3o Ng\u1ecdc", "tuoi": 23, "da_tot_nghiep": false, "diem": [8.5, 9.0], "ghi_chu": null}
{"ten": "Lê Bảo Ngọc", "tuoi": 23, "da_tot_nghiep": false, "diem": [8.5, 9.0], "ghi_chu": null}
{
  "ten": "Lê Bảo Ngọc",
  "tuoi": 23,
  "da_tot_nghiep": false,
  "diem": [
    8.5,
    9.0
  ],
  "ghi_chu": null
}
{'ten': 'Trần An', 'tuoi': 30, 'co_xe': True, 'vo': None} dict
```
Để ý: `False` → `false`, `None` → `null`, và `true` → `True`, `null` → `None` khi đọc về.

### Ví dụ B – `dump` / `load` với tệp

**INPUT**: danh sách 2 học viên, ghi vào `hoc_vien.json` (trong thư mục tạm), rồi đọc lại.

**OUTPUT** (nội dung file):
```text
[
  {
    "ma": 1,
    "ten": "Nguyễn Văn An",
    "thanh_pho": "Hà Nội"
  },
  {
    "ma": 2,
    "ten": "Phạm Thị Bình",
    "thanh_pho": "Đà Nẵng"
  }
]
Giống dữ liệu gốc không? True
Tên người thứ 2: Phạm Thị Bình
```

### Ví dụ C – CSV với `writer` / `reader`

**INPUT**
```python
dong = [["ten", "mon", "diem"],
        ["Lê Bảo Ngọc", "Toán", 9],
        ["Trần, An", "Văn", 7.5]]     # tên có dấu phẩy!
```

**OUTPUT** (nội dung thô của file, rồi đọc bằng `reader`)
```text
ten,mon,diem
Lê Bảo Ngọc,Toán,9
"Trần, An",Văn,7.5
Dòng 1: ['ten', 'mon', 'diem']
Dòng 2: ['Lê Bảo Ngọc', 'Toán', '9']
Dòng 3: ['Trần, An', 'Văn', '7.5']
```
`writer` tự bọc `"Trần, An"` trong dấu nháy kép để dấu phẩy bên trong không bị hiểu thành ngăn cột. Cũng để ý: điểm `9` đọc về là chuỗi `'9'`.

### Ví dụ D – `DictWriter` / `DictReader` + BOM

**INPUT**: 2 sản phẩm `{"ma": "SP01", "ten": "Cà phê sữa", "gia": 25000}` và `{"ma": "SP02", "ten": "Trà đào", "gia": 30000}`.

**OUTPUT**
```text
3 byte đầu của file (BOM): b'\xef\xbb\xbf'
{'ma': 'SP01', 'ten': 'Cà phê sữa', 'gia': '25000'}
{'ma': 'SP02', 'ten': 'Trà đào', 'gia': '30000'}
Tổng giá sau khi ép int: 55000
```

### Ví dụ E – CSV → JSON

**INPUT**: nội dung `ten,tuoi\nHoa,20\nMinh,25\n`

**OUTPUT**
```text
[{"ten": "Hoa", "tuoi": 20}, {"ten": "Minh", "tuoi": 25}]
```

> File [04_json_va_csv.py](04_json_va_csv.py) chạy được toàn bộ các ví dụ trên bằng `python 04_json_va_csv.py`.

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Hay Gặp

> [!WARNING]
> **Cạm bẫy 1: JSON không biết kiểu `set` (và nhiều kiểu khác như `datetime`)**
> ```python
> json.dumps({"tags": {"a", "b"}})
> ```
> Thông báo thật:
> ```text
> TypeError: Object of type set is not JSON serializable
> ```
> **Cách sửa:** đổi sang list trước: `json.dumps({"tags": sorted({"a", "b"})})`. Với ngày giờ, dùng `.isoformat()` thành chuỗi.

> [!WARNING]
> **Cạm bẫy 2: Dùng dấu nháy đơn trong JSON**
> ```python
> json.loads("{'ten': 'An'}")
> ```
> Thông báo thật:
> ```text
> json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
> ```
> JSON chỉ chấp nhận **dấu nháy kép** `"`. Python dict có thể dùng nháy đơn, JSON thì không. **Cách sửa:** sinh chuỗi bằng `json.dumps` thay vì tự gõ tay.

> [!NOTE]
> **Cạm bẫy 3: Dữ liệu "đổi hình" khi đi một vòng**
> `tuple` thành `list`, khóa số thành khóa chữ:
> ```python
> json.loads(json.dumps({"toa_do": (1, 2), 5: "năm"}, ensure_ascii=False))
> # {'toa_do': [1, 2], '5': 'năm'}
> ```

> [!WARNING]
> **Cạm bẫy 4: Quên `ensure_ascii=False` → file đầy `\u00ea`**
> Không lỗi, nhưng khó đọc. Thêm `ensure_ascii=False` và `encoding="utf-8"` khi mở file.

> [!WARNING]
> **Cạm bẫy 5: Quên `newline=""` khi ghi CSV trên Windows**
> Kết quả: giữa các hàng xuất hiện **dòng trống thừa**. **Cách sửa:** `open(..., "w", newline="", encoding="utf-8")`.

> [!WARNING]
> **Cạm bẫy 6: Mở CSV bằng Excel thấy chữ loạn (`Ã¡`)**
> File ghi bằng `utf-8` thường, Excel đoán sai bảng mã. **Cách sửa:** ghi với `encoding="utf-8-sig"`.

> [!WARNING]
> **Cạm bẫy 7: Tưởng CSV đọc về là số**
> ```python
> tong = hang["gia"] + 1000      # hang["gia"] là '25000'
> ```
> ```text
> TypeError: can only concatenate str (not "int") to str
> ```
> **Cách sửa:** `int(hang["gia"]) + 1000`.

> [!NOTE]
> **Cạm bẫy 8: Tên cột có BOM ẩn**
> Nếu đọc file Excel-CSV bằng `utf-8` thường, tên cột đầu tiên thành `'\ufeffma'` chứ không phải `'ma'` → `KeyError: 'ma'`. Đọc bằng `utf-8-sig` là hết.

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

**Bài 1.** Cho `lop = {"ten_lop": "Python Cơ Bản", "si_so": 2, "hoc_vien": ["An", "Bình"]}`. Hãy in ra chuỗi JSON thụt lề 4 khoảng trắng, giữ nguyên tiếng Việt.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import json

lop = {"ten_lop": "Python Cơ Bản", "si_so": 2, "hoc_vien": ["An", "Bình"]}
print(json.dumps(lop, ensure_ascii=False, indent=4))
```
Kết quả:
```text
{
    "ten_lop": "Python Cơ Bản",
    "si_so": 2,
    "hoc_vien": [
        "An",
        "Bình"
    ]
}
```
</details>

**Bài 2.** Ghi danh sách `[{"ten": "Hoa", "diem": 9}, {"ten": "Minh", "diem": 7}]` vào file CSV (trong thư mục tạm) bằng `DictWriter`, rồi đọc lại và in **điểm trung bình**.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import csv
import tempfile
from pathlib import Path

ds = [{"ten": "Hoa", "diem": 9}, {"ten": "Minh", "diem": 7}]
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "diem.csv"
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["ten", "diem"])
        w.writeheader()
        w.writerows(ds)
    with open(p, newline="", encoding="utf-8-sig") as f:
        diem = [int(h["diem"]) for h in csv.DictReader(f)]
print("Điểm trung bình:", sum(diem) / len(diem))
```
Kết quả:
```text
Điểm trung bình: 8.0
```
</details>

**Bài 3.** Một chuỗi JSON bị hỏng: `'{"ten": "An",}'` (thừa dấu phẩy cuối). Viết đoạn code bắt lỗi và in thông báo thân thiện "Dữ liệu JSON không hợp lệ" thay vì để chương trình sập.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import json

chuoi = '{"ten": "An",}'
try:
    json.loads(chuoi)
except json.JSONDecodeError as loi:
    print("Dữ liệu JSON không hợp lệ:", loi.msg)
```
Kết quả:
```text
Dữ liệu JSON không hợp lệ: Illegal trailing comma before end of object
```
(Nội dung thông báo tiếng Anh có thể khác đôi chút giữa các phiên bản Python.)
</details>

**Bài 4 (nâng cao).** Cho `{"ngay": datetime.date(2026, 1, 15)}`. Làm sao để `json.dumps` không báo lỗi?

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```python
import json
import datetime

du_lieu = {"ngay": datetime.date(2026, 1, 15)}
print(json.dumps(du_lieu, default=str))
```
Kết quả:
```text
{"ngay": "2026-01-15"}
```
Tham số `default=` là "người phiên dịch dự phòng": gặp kiểu JSON không biết thì gọi hàm này để đổi thành chuỗi.
</details>

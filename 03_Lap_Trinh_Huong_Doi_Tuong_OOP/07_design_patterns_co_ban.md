# 🏛️ BÀI 07: CÁC MẪU THIẾT KẾ (DESIGN PATTERNS) KINH ĐIỂN TRONG PYTHON

> **Góc nhìn người học**: Bạn hãy tưởng tượng các Mẫu thiết kế (Design Patterns) giống như **bản thiết kế kiến trúc chuẩn mực khi xây nhà**. Khi xây cầu thang, người ta không phát minh lại bậc thang hình gì, mà áp dụng tỷ lệ chuẩn đã được hàng triệu kỹ sư đúc kết qua hàng trăm năm để vừa vặn bước chân và an toàn nhất. Trong lập trình cũng vậy: 23 mẫu thiết kế GoF (Gang of Four) chính là các công thức giải quyết những bài toán hóc búa thường gặp nhất!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Học Design Patterns?

Khi bắt đầu học OOP, bạn biết cách tạo Lớp và Đối tượng. Nhưng khi bước vào các dự án lớn:
- Làm sao để chắc chắn cả hệ thống chỉ kết nối tới **duy nhất 1 tệp cấu hình** mà không bị tạo lung tung nhiều bản sao gây xung đột? ➔ **Mẫu Singleton**.
- Làm sao để khi muốn thêm một cổng gửi thông báo mới (như Zalo, Telegram), bạn không cần phải sửa nát mã nguồn cũ mà chỉ cần gắn thêm mô-đun mới? ➔ **Mẫu Factory**.
- Làm sao để người dùng có thể đổi cách thanh toán (MoMo, ZaloPay, Thẻ tín dụng, Tiền mặt) ngay khi đang thanh toán mà không cần phải viết hàng chục câu lệnh `if/else` rối rắm? ➔ **Mẫu Strategy**.
- Làm sao để khi một sự kiện xảy ra (như có bài viết mới, giá vàng thay đổi), hàng ngàn người dùng đã đăng ký sẽ tự động nhận được thông báo tức thì? ➔ **Mẫu Observer**.

---

## 2. Bảng Tóm Tắt 4 Mẫu Thiết Kế Phổ Biến Nhất

| Tên Mẫu Thiết Kế | Ẩn dụ đời thực | Mục đích cốt lõi | Dấu hiệu nhận biết trong Python |
| :--- | :--- | :--- | :--- |
| **Singleton** | Một quốc gia chỉ có 1 vị Tổng thống duy nhất | Đảm bảo một Class chỉ có duy nhất 1 cá thể (Instance) tồn tại | Ghi đè phương thức `__new__` để trả về `_instance` cũ |
| **Factory Method** | Xưởng sản xuất xe hơi (khách yêu cầu xe tải hay xe con thì xưởng tự đúc) | Tách biệt việc tạo đối tượng khỏi mã nghiệp vụ chính | Một hàm/lớp tĩnh nhận tham số chuỗi và trả về đối tượng con tương ứng |
| **Strategy** | Bác tài chọn cung đường (đi cao tốc, đường tránh hay đường làng tùy thời tiết) | Đóng gói các thuật toán xử lý vào các lớp riêng biệt để hoán đổi lúc chạy | Đối tượng chính chứa một thuộc tính `strategy`, gọi `strategy.do_action()` |
| **Observer** | Nút bấm "Đăng ký nhận chuông" trên kênh YouTube | Khi trạng thái của đối tượng thay đổi, tất cả bên theo dõi đều tự động nhận tin | Danh sách `subscribers: list`, phương thức `notify_all()` |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi nằm tại tệp `07_design_patterns_co_ban.py`.

### 3.1. Triển khai Singleton bằng cách can thiệp `__new__`
```python
class CauHinhHeThong:
    _instance = None

    def __new__(cls, *args, **kwargs):
        # Nếu chưa từng có cá thể nào, mới tạo mới một lần duy nhất
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.du_lieu = {}
        return cls._instance

# Kiểm chứng:
cfg1 = CauHinhHeThong()
cfg1.du_lieu["database"] = "postgres://localhost:5432/db"

cfg2 = CauHinhHeThong()
print("cfg1 và cfg2 cùng là một?", cfg1 is cfg2) # True
print("Đọc db từ cfg2:", cfg2.du_lieu["database"]) # postgres://localhost:5432/db
```

### 3.2. Linh hoạt đổi cách thanh toán với Strategy Pattern
```python
from abc import ABC, abstractmethod

class ChienLuocThanhToan(ABC):
    @abstractmethod
    def thanh_toan(self, tien: float) -> str: pass

class MoMo(ChienLuocThanhToan):
    def thanh_toan(self, tien: float) -> str:
        return f"Thanh toán {tien:,.0f} VND qua MoMo."

class TheTinDung(ChienLuocThanhToan):
    def thanh_toan(self, tien: float) -> str:
        return f"Thanh toán {tien:,.0f} VND qua Thẻ tín dụng Visa."

class DonHang:
    def __init__(self, chien_luoc: ChienLuocThanhToan):
        self.chien_luoc = chien_luoc

    def xu_ly(self, tien: float):
        print(self.chien_luoc.thanh_toan(tien))

# Khách chọn MoMo
dh = DonHang(MoMo())
dh.xu_ly(500000)

# Khách đổi ý quẹt thẻ Visa
dh.chien_luoc = TheTinDung()
dh.xu_ly(500000)
```

### 3.3. Kết quả hiển thị khi chạy `python 07_design_patterns_co_ban.py`:
```text
[1. KIỂM CHỨNG SINGLETON]
cfg1 is cfg2: True
Dữ liệu đọc từ cfg2: Học Python Pro

[2. KIỂM CHỨNG FACTORY]
[EMAIL gửi tới an@gmail.com]: Đơn hàng của bạn đã được đóng gói!
[ZALO gửi tới 0901234567]: Đơn hàng của bạn đã được đóng gói!

[3. KIỂM CHỨNG STRATEGY]
Đã thanh toán 250,000 VND qua Ví điện tử MoMo (Quét mã QR).
Đã quẹt thẻ tín dụng Visa/MasterCard số tiền 1,200,000 VND.

[4. KIỂM CHỨNG OBSERVER]
🎬 Kênh [Lập Trình Python Cùng AI] vừa đăng video: 'Hướng dẫn làm chủ Python 3.15 trong 30 phút'
  🔔 [Văn An] nhận được thông báo: Có video mới 'Hướng dẫn làm chủ Python 3.15 trong 30 phút'!
  🔔 [Thanh Bình] nhận được thông báo: Có video mới 'Hướng dẫn làm chủ Python 3.15 trong 30 phút'!
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quá lạm dụng Design Pattern (Over-engineering)
Người mới học Design Pattern rất hay mắc bệnh: *"Tay cầm chiếc búa, nhìn đâu cũng thấy cây đinh"*.
- Một bài toán đơn giản chỉ cần 1 hàm 5 dòng nhưng bạn lại vẽ ra 4 Class, 1 Factory, 1 Observer khiến code trở nên cồng kềnh khó đọc.
- **Lời khuyên**: Hãy bắt đầu từ cách đơn giản nhất (KISS - Keep It Simple, Stupid). Chỉ áp dụng Design Pattern khi bài toán thực sự phát sinh sự phức tạp và đòi hỏi khả năng mở rộng!

### ⚠️ Bẫy 2: Singleton trong môi trường đa luồng (Multi-threading)
Nếu hai luồng chạy song song cùng lúc kiểm tra `cls._instance is None`, cả hai có thể cùng nhảy vào tạo ra hai cá thể khác nhau! Trong môi trường thực tế, người ta cần thêm khóa `threading.Lock()` theo kỹ thuật Double-Checked Locking:

```python
import threading

class ThreadSafeSingleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:  # Kiểm tra lần 2 bên trong khóa an toàn
                    cls._instance = super().__new__(cls)
                    cls._instance.du_lieu = {}
        return cls._instance
```

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Factory tạo đối tượng kết nối Cơ sở dữ liệu
Xây dựng một Factory `XuongDatabase.ket_noi(loai: str)`:
- Nếu truyền `"sqlite"` ➔ trả về đối tượng `KetNoiSQLite` (có phương thức `chay_lenh(sql)` in ra `"Chạy SQLite: {sql}"`).
- Nếu truyền `"mysql"` ➔ trả về đối tượng `KetNoiMySQL` (in ra `"Chạy MySQL: {sql}"`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
from abc import ABC, abstractmethod

class KetNoiDB(ABC):
    @abstractmethod
    def chay_lenh(self, sql: str): pass

class KetNoiSQLite(KetNoiDB):
    def chay_lenh(self, sql: str):
        print(f"[SQLite]: Thực thi câu lệnh '{sql}'")

class KetNoiMySQL(KetNoiDB):
    def chay_lenh(self, sql: str):
        print(f"[MySQL]: Thực thi câu lệnh '{sql}'")

class XuongDatabase:
    @staticmethod
    def ket_noi(loai: str) -> KetNoiDB:
        loai = loai.lower().strip()
        if loai == "sqlite":
            return KetNoiSQLite()
        elif loai == "mysql":
            return KetNoiMySQL()
        raise ValueError(f"Không hỗ trợ CSDL: {loai}")

db = XuongDatabase.ket_noi("sqlite")
db.chay_lenh("SELECT * FROM users")
```
</details>

---

### 📝 Bài tập 2: Ứng dụng Strategy tính tiền vận chuyển
Một sàn thương mại điện tử có 3 cách vận chuyển đơn hàng:
- `GiaoTieuChuan`: Phí cố định 20,000 VND.
- `GiaoNhanh`: Phí 35,000 VND.
- `GiaoHoaToc`: Phí 50,000 VND + 5,000 VND cho mỗi kg trọng lượng vượt quá 2kg.
Hãy áp dụng mẫu Strategy để thiết kế tính năng này.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
class ChienLuocVanChuyen:
    def tinh_phi(self, khoi_luong_kg: float) -> float:
        raise NotImplementedError

class GiaoTieuChuan(ChienLuocVanChuyen):
    def tinh_phi(self, khoi_luong_kg: float) -> float:
        return 20000

class GiaoNhanh(ChienLuocVanChuyen):
    def tinh_phi(self, khoi_luong_kg: float) -> float:
        return 35000

class GiaoHoaToc(ChienLuocVanChuyen):
    def tinh_phi(self, khoi_luong_kg: float) -> float:
        phi = 50000
        if khoi_luong_kg > 2.0:
            phi += (khoi_luong_kg - 2.0) * 5000
        return phi

# Thử nghiệm:
don_hang_nang = 4.0 # 4 kg
van_chuyen = GiaoHoaToc()
print(f"Phí hỏa tốc cho 4kg: {van_chuyen.tinh_phi(don_hang_nang):,.0f} VND") # 60,000 VND
```
</details>

---

### 📝 Bài tập 3: Mô phỏng cảm biến nhiệt độ cảnh báo cháy bằng Observer Pattern
Tạo lớp `CamBienNhietDo`:
- Có phương thức `cap_nhat_nhiet_do(do_c)`.
- Khi nhiệt độ vượt quá `60°C`, tự động gửi cảnh báo đến tất cả các còi báo động (`CoiBaoChay`) và thông báo cho lính cứu hỏa (`DoiCuuHoa`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
class NguoiNhanCanhBao:
    def canh_bao(self, nhiet_do: float): pass

class CoiBaoChay(NguoiNhanCanhBao):
    def canh_bao(self, nhiet_do: float):
        print(f"  🚨 [CÒI HÚ IN ỎI]: Nhiệt độ đạt mức nguy hiểm {nhiet_do}°C!")

class DoiCuuHoa(NguoiNhanCanhBao):
    def canh_bao(self, nhiet_do: float):
        print(f"  🚒 [ĐỘI CỨU HỎA 114]: Nhận tín hiệu báo cháy tại phòng điều khiển ({nhiet_do}°C)!")

class CamBienNhietDo:
    def __init__(self):
        self._danh_sach: list[NguoiNhanCanhBao] = []

    def dang_ky(self, thiet_bi: NguoiNhanCanhBao):
        self._danh_sach.append(thiet_bi)

    def cap_nhat_nhiet_do(self, do_c: float):
        print(f"\n[Cảm biến ghi nhận]: {do_c}°C")
        if do_c > 60.0:
            for tb in self._danh_sach:
                tb.canh_bao(do_c)

# Khởi tạo hệ thống
cam_bien = CamBienNhietDo()
cam_bien.dang_ky(CoiBaoChay())
cam_bien.dang_ky(DoiCuuHoa())

cam_bien.cap_nhat_nhiet_do(35) # Bình thường
cam_bien.cap_nhat_nhiet_do(72) # Hú còi và gọi cứu hỏa ngay!
```
</details>


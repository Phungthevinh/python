# 📘 BÀI 02: KỶ NGUYÊN FREE-THREADED PYTHON (PEP 703 - BỎ KHÓA GIL)

---

## 🎯 Góc Nhìn Người Học: Viên Cảnh Sát Giao Thông Và Ngã Tư 16 Làn Xe

Suốt hơn 30 năm lịch sử của Python (từ phiên bản 1.0 năm 1991 đến Python 3.12 năm 2023), cộng đồng lập trình viên luôn có một câu hỏi nhức nhối:  
*"Tại sao máy tính của tôi có chip 16 nhân cực mạnh, nhưng khi chạy nhiều Thread trong Python để tính toán thì nó chỉ dùng đúng 1 nhân CPU duy nhất?"*.

Thủ phạm đứng sau hiện tượng đó chính là **GIL (Global Interpreter Lock - Khóa Thông Dịch Viên Toàn Cục)**:
- **Hình ảnh ví von**: Hãy tưởng tượng chip CPU của bạn là một **ngã tư đường có 16 làn xe chạy song song**. Nhưng CPython lại bố trí một **viên cảnh sát giao thông (GIL)** đứng ở giữa ngã tư. Dù có bao nhiêu xe (threads) đến ngã tư đi chăng nữa, viên cảnh sát chỉ cho phép **đúng 1 chiếc xe duy nhất được di chuyển tại một thời điểm**! 15 chiếc xe còn lại phải tắt máy đứng chờ!

---

## 1. Nguồn Gốc Sâu Xa: Tại Sao Python Từng Cần GIL Suốt 30 Năm?

Vào những năm 1990, khi Guido van Rossum tạo ra Python:
1. **Máy tính thời đó chỉ có 1 nhân CPU**: Việc có GIL không hề làm chậm chương trình đơn lõi.
2. **Cơ chế đếm tham chiếu (Reference Counting)**:
   - Trong CPython, mỗi đối tượng đều có một biến đếm số lượng người trỏ vào nó (`ob_refcnt`). Khi biến đếm tụt về 0, đối tượng bị thu hồi khỏi RAM.
   - Nếu 2 luồng cùng lúc tăng hoặc giảm biến đếm này mà không có khóa, bộ nhớ sẽ bị hỏng dữ liệu (Dangling pointer hoặc memory leak) làm sập chương trình CPython ngay lập tức.
3. **Tại sao không thể bỏ GIL dễ dàng trong quá khứ?**:
   - Nếu thay GIL bằng hàng triệu cái khóa nhỏ li ti cho từng đối tượng (Fine-grained locking), chi phí đóng/mở khóa sẽ làm cho các chương trình chạy đơn luồng (Single-thread) bị **chậm đi tới 30% - 50%**!
   - Không ai chấp nhận đánh đổi hiệu năng của 99% người dùng đơn luồng chỉ để phục vụ số ít tác vụ đa luồng.

---

## 2. Bước Ngoặt Lịch Sử: PEP 703, PEP 779 & Lộ Trình Free-Threaded CPython (3.13 ➔ 3.15)

Được dẫn dắt bởi Sam Gross (kỹ sư tại Meta) và ban điều hành Python Core:
- **Giải pháp cách mạng (PEP 703)**:
  1. **Biased Reference Counting**: Luồng tạo ra đối tượng được phép thay đổi biến đếm mà không cần khóa. Chỉ khi luồng khác can thiệp mới kích hoạt khóa nguyên tử (Atomic operations).
  2. **Bộ cấp phát bộ nhớ Mimalloc**: Quản lý bộ nhớ phân tán theo từng luồng, giảm tối đa xung đột tranh chấp RAM.
  3. **Bỏ hoàn toàn khóa GIL**: Các luồng Python giờ đây có thể chạy song song thực sự 100% trên tất cả các nhân của chip CPU!
- **Các cột mốc chính thức**:
  - **Python 3.13 (2024)**: Ra mắt bản build free-threaded (`python3.13t`) ở trạng thái **thử nghiệm (experimental)**.
  - **Python 3.14 (2025 - PEP 779)**: Free-threaded Python chính thức bước sang **Giai đoạn II (Officially Supported)** — không còn là thử nghiệm, được hỗ trợ chính thức bởi hệ sinh thái công cụ và phân phối wheel.
  - **Python 3.15 (2026 - PEP 803 / 820 / 793)**: Mở rộng **Stable ABI cho Free-Threaded Builds**, giúp các thư viện C-extension hỗ trợ chạy không GIL bền vững hơn qua nhiều phiên bản.

---

## 3. CẢNH BÁO CỰC KỲ QUAN TRỌNG: Bỏ GIL Có Nghĩa Là Không Cần Khóa Nữa?

> [!CAUTION]
> **ĐÂY LÀ HIỂU LẦM TAI HẠI NHẤT CỦA LẬP TRÌNH VIÊN KHI BỎ GIL!**  
> *"Python đã bỏ GIL rồi, từ nay tôi không cần dùng `threading.Lock` nữa đúng không?"*  
> **CÂU TRẢ LỜI LÀ: HOÀN TOÀN SAI! BẠN VẪN BẮT BUỘC PHẢI DÙNG LOCK!**

### Tại sao?
- **Khóa GIL** chỉ bảo vệ **nội bộ cấu trúc dữ liệu của CPython** (như số đếm tham chiếu, danh sách module C, garbage collector).
- Khóa GIL **KHÔNG BAO GIỜ bảo vệ logic nghiệp vụ của bạn**!
- Ví dụ: Hai luồng cùng rút tiền từ một tài khoản ngân hàng, hoặc 4 luồng cùng tăng một biến đếm `count += 1`. Nếu không có `threading.Lock`, dữ liệu nghiệp vụ của bạn vẫn bị ghi đè và sai lệch (Race Condition) như bình thường!
- Thậm chí, trong môi trường Free-threaded khi các luồng chạy song song thật sự ở tốc độ cao hơn, **Race condition còn xảy ra thường xuyên và khốc liệt hơn nữa nếu thiếu Lock**!

---

## 4. Cách Kiểm Tra Và Sử Dụng Free-Threaded Python

Từ Python 3.13+, Python bổ sung hàm chuẩn trong module `sys`:

```python
import sys

# Kiểm tra xem bản Python này có hỗ trợ và đang bật hay tắt GIL
if hasattr(sys, "_is_gil_enabled"):
    dang_bat_gil = sys._is_gil_enabled()
    if dang_bat_gil:
        print("Môi trường Standard GIL (Khóa GIL đang bật)")
    else:
        print("🚀 Kỷ nguyên Free-Threaded CPython (GIL đã tắt hoàn toàn)!")
else:
    print("Phiên bản Python < 3.13 (GIL luôn luôn bật)")
```

### Cách chạy với cờ vô hiệu hóa GIL:
Trên các bản build hỗ trợ free-threading (thường có ký tự `t` ở đuôi như `python3.14t` hoặc `python3.15t`):
```bash
# Chạy trực tiếp bằng bản build free-threaded (GIL tắt mặc định):
python3.15t script.py

# Hoặc bật/tắt tường minh khi khởi chạy trên bản build free-threaded:
python3.15t -X gil=0 script.py

# Hoặc thiết lập qua biến môi trường:
export PYTHON_GIL=0
python3.15t script.py
```

### Ví dụ INPUT / OUTPUT (từ `02_free_threaded_python_no_gil.py`)
```text
--- INPUT ---: Kiểm tra qua sys._is_gil_enabled() trên Python 3.15.2 (Standard build)
--- OUTPUT ---:
  * Phiên bản Python hiện tại: 3.15.2
  * Trạng thái GIL: BẬT (Standard GIL Mode).

--- INPUT ---: 4 luồng cùng cập nhật biến đếm chung 5,000 lần có threading.Lock
--- OUTPUT ---: Kết quả biến đếm có Lock: 20,000 (Đúng chuẩn 20,000)
```

---

## 5. Bảng Tóm Tắt Tác Động Của PEP 703

| Khía cạnh | Standard CPython (Có GIL) | Free-threaded CPython (Không GIL) |
| :--- | :--- | :--- |
| **Tác vụ CPU-Bound Đa luồng** | Chỉ dùng được 1 nhân CPU, không nhanh hơn | Dùng 100% tất cả các nhân, tăng tốc tuyến tính |
| **Tác vụ I/O-Bound (Mạng, Đĩa)** | Nhanh bình thường (GIL tự nhả khi chờ I/O) | Nhanh như cũ |
| **Các thư viện C-Extension (C-API)** | Hoạt động trơn tru 30 năm qua | Cần cập nhật để hỗ trợ thread-safety không GIL |
| **An toàn luồng tầng ứng dụng** | Cần `threading.Lock` | **Vẫn bắt buộc cần `threading.Lock`** |

---

## 6. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Viết hàm an toàn luồng với Free-Threaded Python
Hãy xây dựng một lớp `TaiKhoanNganHang` có số dư ban đầu `so_du = 10_000_000`. Viết phương thức `rut_tien(so_tien)` sao cho khi 10 luồng cùng lúc rút tiền trong môi trường Free-threaded, số dư tài khoản không bao giờ bị âm hoặc bị sai lệch số liệu.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import threading

class TaiKhoanNganHang:
    def __init__(self, so_du_dau: float):
        self._so_du = so_du_dau
        self._khoa = threading.Lock()

    def rut_tien(self, so_tien: float) -> bool:
        with self._khoa:  # Luôn dùng Lock để bảo vệ tài nguyên chia sẻ
            if self._so_du >= so_tien:
                self._so_du -= so_tien
                return True
            return False

    @property
    def so_du(self) -> float:
        with self._khoa:
            return self._so_du

# Dù có GIL hay không GIL, tài khoản luôn được bảo vệ an toàn 100%!
```
</details>

# 📘 BÀI 05: CẤU TRÚC DỮ LIỆU THUẬT TOÁN (HEAPQ - HÀNG ĐỢI ƯU TIÊN VÀ BISECT - TÌM KIẾM NHỊ PHÂN)

> **Góc nhìn người học**: Bạn hãy tưởng tượng mình là **bác sĩ trưởng một phòng cấp cứu bệnh viện**:
> - Bệnh nhân đến khám không thể xếp hàng theo thứ tự ai đến trước khám trước (FIFO thông thường). Một người bị xước tay đến lúc 7h sáng không thể khám trước một ca tai nạn nguy kịch chuyển đến lúc 7h05!
> - Bạn cần một cơ chế tự động: mỗi khi có ca bệnh mới chuyển vào, hệ thống tự động sắp xếp sao cho **ca bệnh có độ khẩn cấp cao nhất luôn nổi lên ngay trên đỉnh bàn mổ** để bác sĩ xử lý ngay lập tức! Đó chính là cấu trúc **Hàng đợi ưu tiên (Priority Queue)** với cây đống **Min-Heap** của module `heapq`!
> - Và khi cần tra cứu nhanh xem chỉ số huyết áp của bệnh nhân rơi vào bậc nào (bình thường, tiền cao huyết áp, cao độ 1, cao độ 2), thay vì viết 10 câu `if-elif-else` chạy chậm chạp, bạn dùng chiếc thước kẻ chia vạch **`bisect`** để tìm ra vị trí chuẩn xác trong nháy mắt!

---

## 1. Khái Niệm Là Gì & Tại Sao Lập Trình Viên Chuyên Nghiệp Cần `heapq` & `bisect`?

Trong mọi kỳ phỏng vấn lập trình viên (LeetCode) và hệ thống backend lớn:
1. **Tìm Top K phần tử lớn nhất/nhỏ nhất**: Nếu bạn có 1 triệu sản phẩm và muốn tìm Top 10 sản phẩm bán chạy nhất, việc sắp xếp toàn bộ danh sách `sorted()` sẽ tốn $O(n \log n)$ và tốn rất nhiều RAM. Trong khi đó, `heapq.nlargest(10, ds)` chỉ tốn $O(n \log k)$ - chạy nhanh gấp hàng chục lần!
2. **Cây đống Min-Heap (`heapq`)**: Đảm bảo phần tử nhỏ nhất luôn nằm ở vị trí đỉnh `h[0]`. Mỗi lần thêm (`heappush`) hoặc lấy ra (`heappop`), cây đống tự động cân bằng lại chỉ mất thời gian $O(\log n)$.
3. **Tìm kiếm nhị phân (`bisect`)**: Thay vì duyệt từ đầu đến cuối $O(n)$, thuật toán chia đôi tìm kiếm (Binary Search) giúp tìm vị trí chèn trong mảng $1,000,000$ phần tử chỉ sau tối đa **20 lần so sánh** ($O(\log n)$)!

---

## 2. Bảng Cú Pháp & Các Hàm Cốt Lõi

### Bảng các hàm trong module `heapq`:
| Hàm / Cú pháp | Độ phức tạp | Ý nghĩa hành động |
| :--- | :--- | :--- |
| `heapq.heapify(ds)` | $O(n)$ cực nhanh | Biến đổi một danh sách `list` thường thành Min-Heap tại chỗ |
| `heapq.heappush(h, x)` | $O(\log n)$ | Đẩy phần tử `x` vào đống và tự động nổi về đúng vị trí |
| `heapq.heappop(h)` | $O(\log n)$ | Rút và trả về phần tử nhỏ nhất ở đỉnh đống |
| `heapq.heappushpop(h, x)` | $O(\log n)$ | Đẩy `x` vào rồi rút phần tử nhỏ nhất ra (nhanh hơn gọi lẻ 2 hàm) |
| `heapq.nlargest(k, ds, key=...)` | $O(n \log k)$ | Trả về danh sách $k$ phần tử lớn nhất |
| `heapq.nsmallest(k, ds, key=...)` | $O(n \log k)$ | Trả về danh sách $k$ phần tử nhỏ nhất |

### Bảng các hàm trong module `bisect`:
*(⚠️ Điều kiện tiên quyết: Mảng bắt buộc phải được sắp xếp tăng dần từ trước!)*
| Hàm / Cú pháp | Độ phức tạp | Ý nghĩa hành động |
| :--- | :--- | :--- |
| `bisect.bisect_left(ds, x)` | $O(\log n)$ | Tìm vị trí index chèn `x` (nếu có phần tử trùng, đứng trước phần tử trùng) |
| `bisect.bisect_right(ds, x)` | $O(\log n)$ | Tìm vị trí index chèn `x` (nếu có phần tử trùng, đứng sau phần tử trùng) |
| `bisect.insort_left(ds, x)` | $O(n)$ chèn mảng | Tìm vị trí nhị phân và chèn `x` vào `ds`, giữ mảng luôn sắp xếp |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `05_heapq_va_bisect_thuat_toan_du_lieu.py`.

### 3.1. Hàng đợi ưu tiên (Priority Queue) điều phối công việc
```python
import heapq

# Dữ liệu dạng Tuple: (độ_ưu_tiên, công_việc)
# Số ưu tiên càng nhỏ (1, 2, 3...) thì càng được làm trước!
hang_doi = []
heapq.heappush(hang_doi, (3, "Gửi báo cáo tuần"))
heapq.heappush(hang_doi, (1, "Khắc phục sự cố sập server"))
heapq.heappush(hang_doi, (2, "Họp phòng ban"))

while hang_doi:
    uu_tien, viec = heapq.heappop(hang_doi)
    print(f"Xử lý [Ưu tiên #{uu_tien}]: {viec}")
```
**Output tương ứng:**
```text
Xử lý [Ưu tiên #1]: Khắc phục sự cố sập server
Xử lý [Ưu tiên #2]: Họp phòng ban
Xử lý [Ưu tiên #3]: Gửi báo cáo tuần
```

### 3.2. Tra cứu bậc thang xếp loại học lực bằng `bisect` (Không cần if-else)
```python
import bisect

# Bảng mốc điểm cắt: dưới 50 là F, 50-64 là D, 65-79 là C, 80-89 là B, 90+ là A
moc_diem = [50, 65, 80, 90]
xep_loai = ["F", "D", "C", "B", "A"]

def tinh_xep_loai(diem: float) -> str:
    # bisect_right tìm đúng chỉ số nhóm trong O(log n)
    idx = bisect.bisect_right(moc_diem, diem)
    return xep_loai[idx]

print("Điểm 45 :", tinh_xep_loai(45)) # F
print("Điểm 75 :", tinh_xep_loai(75)) # C
print("Điểm 95 :", tinh_xep_loai(95)) # A
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên rằng Python chỉ có Min-Heap, muốn làm Max-Heap thì làm sao?
`heapq` trong Python mặc định luôn là **Min-Heap** (phần tử nhỏ nhất ở đỉnh). Nếu bạn muốn tạo **Max-Heap** (phần tử lớn nhất ở đỉnh):
- **Mẹo kinh điển**: Nhân giá trị với `-1` khi đẩy vào đống:
  ```python
  # Đẩy số 10, 50, 20 vào Max-Heap
  max_heap = []
  heapq.heappush(max_heap, -10)
  heapq.heappush(max_heap, -50)
  heapq.heappush(max_heap, -20)

  # Khi rút ra, đổi dấu lại thành dương:
  lon_nhat = -heapq.heappop(max_heap)
  print(lon_nhat) # 50 (Phần tử lớn nhất!)
  ```

### ⚠️ Bẫy 2: Dùng `bisect` trên mảng chưa được sắp xếp
Nếu mảng đầu vào của bạn là `[30, 10, 50, 20]` (lộn xộn), hàm `bisect` sẽ trả về kết quả **hoàn toàn sai lệch** mà không báo lỗi!
- **Khắc phục**: Luôn đảm bảo mảng đã được `ds.sort()` trước khi đưa vào `bisect`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tìm K phần tử gần giá trị X nhất
Cho một mảng đã sắp xếp: `arr = [10, 12, 15, 17, 18, 20, 25]`.
Hãy dùng `bisect` hoặc `heapq` để tìm `k = 3` phần tử trong mảng có khoảng cách gần nhất với giá trị `x = 16`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import heapq

def k_phan_tu_gan_nhat(arr: list, k: int, x: int) -> list:
    # Dùng heapq.nsmallest với tiêu chí là khoảng cách tuyệt đối abs(so - x)
    return heapq.nsmallest(k, arr, key=lambda so: (abs(so - x), so))

ds = [10, 12, 15, 17, 18, 20, 25]
print("3 phần tử gần 16 nhất:", k_phan_tu_gan_nhat(ds, 3, 16))
# Output: [15, 17, 18] (Khoảng cách lần lượt là 1, 1, 2)
```
</details>

---

### 📝 Bài tập 2: Tính thuế thu nhập cá nhân lũy tiến từng phần bằng `bisect`
Biểu thuế thu nhập cá nhân lũy tiến:
- Đến 5 triệu: thuế suất 5%
- Trên 5 triệu đến 10 triệu: thuế suất 10%
- Trên 10 triệu đến 18 triệu: thuế suất 15%
- Trên 18 triệu đến 32 triệu: thuế suất 20%
- Trên 32 triệu: thuế suất 25%

Hãy viết hàm tra cứu thuế suất của một mức thu nhập chịu thuế bằng `bisect`.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import bisect

cac_moc_trieu = [5, 10, 18, 32]
thue_suat = [0.05, 0.10, 0.15, 0.20, 0.25]

def tra_cuu_thue_suat(thu_nhap_trieu: float) -> float:
    idx = bisect.bisect_right(cac_moc_trieu, thu_nhap_trieu)
    return thue_suat[idx]

print("Thu nhập 4 triệu  -> Thuế suất:", tra_cuu_thue_suat(4))  # 5%
print("Thu nhập 15 triệu -> Thuế suất:", tra_cuu_thue_suat(15)) # 15%
print("Thu nhập 50 triệu -> Thuế suất:", tra_cuu_thue_suat(50)) # 25%
```
</details>

---

### 📝 Bài tập 3: Hợp nhất K danh sách đã sắp xếp (Merge K Sorted Lists)
Cho 3 danh sách đã được sắp xếp tăng dần:
`ds1 = [1, 4, 7]`, `ds2 = [2, 5, 8]`, `ds3 = [3, 6, 9]`.
Hãy dùng hàm `heapq.merge()` để hợp nhất cả 3 danh sách thành một danh sách duy nhất `[1, 2, 3, 4, 5, 6, 7, 8, 9]` với hiệu năng tối ưu dạng Generator lười biếng.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import heapq

ds1 = [1, 4, 7]
ds2 = [2, 5, 8]
ds3 = [3, 6, 9]

# heapq.merge nhận nhiều iterator đã sắp xếp và trả về generator hợp nhất O(N log K)
hop_nhat = list(heapq.merge(ds1, ds2, ds3))
print("Danh sách sau khi hợp nhất:", hop_nhat)
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]
```
</details>


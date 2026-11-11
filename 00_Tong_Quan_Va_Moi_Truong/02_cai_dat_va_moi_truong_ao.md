# ⚙️ BÀI 02: CÀI ĐẶT VÀ THIẾT LẬP MÔI TRƯỜNG LẬP TRÌNH CHUẨN

---

## 💡 1. Khái Niệm Này Là Gì & Tại Sao Cần Môi Trường Ảo (Virtual Environment)?

### Ẩn dụ đời thực: Căn phòng trọ riêng biệt cho từng dự án
Hãy tưởng tượng bạn sống trong một ngôi nhà tập thể:
- Nếu tất cả mọi người cùng dùng chung một chiếc tủ lạnh: Bạn A mua nước ngọt loại mới, bạn B thích sữa chua chua chua, đồ ăn lẫn lộn và chẳng mấy chốc đồ dùng của người này đè nát đồ dùng của người kia, gây ra tranh cãi nảy lửa.
- **Giải pháp:** Mỗi người thuê một căn phòng trọ khép kín độc lập, có tủ lạnh riêng, bếp riêng. Bạn tha hồ nấu nướng mua sắm mà không bao giờ sợ ảnh hưởng tới bất kỳ ai khác!

Trong lập trình Python:
- **Hệ thống toàn cục (Global Python)**: Chính là chiếc tủ lạnh chung.
- **Môi trường ảo (Virtual Environment - `venv`)**: Là căn phòng trọ riêng biệt của từng dự án.

Nếu Dự án 1 cần thư viện `requests` bản cũ 2.25, còn Dự án 2 cần `requests` bản mới 2.31, nếu cài vào Global sẽ dẫn đến xung đột phiên bản nghiêm trọng (**Dependency Hell**). Môi trường ảo tạo ra một thư mục biệt lập chứa bản sao Python và kho thư viện `site-packages` riêng cho từng dự án.

---

## 🛠️ 2. Bảng Cú Pháp & Quy Trình Quản Lý Môi Trường Ảo

| Thao tác | Cú pháp lệnh | Mục đích |
| :--- | :--- | :--- |
| **Kiểm tra phiên bản** | `python --version` hoặc `py --version` | Xác nhận Python đã cài đặt thành công |
| **Tạo môi trường ảo** | `python -m venv .venv` | Tạo thư mục `.venv` cách ly độc lập |
| **Kích hoạt trên Windows (PowerShell)** | `.venv\Scripts\Activate.ps1` | Bật môi trường ảo trên PowerShell |
| **Kích hoạt trên Windows (CMD)** | `.venv\Scripts\activate.bat` | Bật môi trường ảo trên Command Prompt |
| **Kích hoạt trên macOS / Linux** | `source .venv/bin/activate` | Bật môi trường ảo trên Bash / Zsh |
| **Cài đặt gói thư viện** | `pip install <tên_gói>` | Tải gói từ PyPI vào riêng `.venv` |
| **Xuất danh sách thư viện** | `pip freeze > requirements.txt` | Lưu danh sách gói để chia sẻ dự án |
| **Cài đặt từ danh sách** | `pip install -r requirements.txt` | Cài đặt lại toàn bộ gói trên máy khác |
| **Hủy kích hoạt (Thoát)** | `deactivate` | Trở về môi trường dòng lệnh thông thường |

---

## 📥📤 3. Ví Dụ Thực Tế Minh Họa Quy Trình Chuẩn A-Z

Dưới đây là chuỗi lệnh thực tế mà mọi lập trình viên chuyên nghiệp đều thực hiện khi bắt đầu một dự án mới:

```bash
# --- BƯỚC 1: TẠO THƯ MỤC DỰ ÁN VÀ KHỞI TẠO VENV ---
mkdir my_project
cd my_project
python -m venv .venv

# --- BƯỚC 2: KÍCH HOẠT MÔI TRƯỜNG ẢO ---
# Trên Windows PowerShell:
.venv\Scripts\Activate.ps1
# (Dấu nhắc lệnh terminal xuất hiện tiền tố '(.venv)')

# --- BƯỚC 3: CÀI ĐẶT THƯ VIỆN & XUẤT REQUIREMENTS ---
pip install rich
pip freeze > requirements.txt

# --- BƯỚC 4: KIỂM TRA NỘI DUNG FILE REQUIREMENTS.TXT ---
cat requirements.txt
# Output hiển thị: rich==13.9.4 (kèm các phụ thuộc markdown-it-py, pygments...)

# --- BƯỚC 5: KẾT THÚC LÀM VIỆC ---
deactivate
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Hay Gặp

> [!CAUTION]
> **Cạm bẫy 1: Lỗi UnauthorizedAccess trên Windows PowerShell**  
> Khi gõ `.venv\Scripts\Activate.ps1`, PowerShell báo lỗi màu đỏ rực:  
> `File ... Activate.ps1 cannot be loaded because running scripts is disabled on this system.`  
> **Nguyên nhân:** Windows mặc định chặn chạy script lạ vì lý do bảo mật.  
> **Cách khắc phục:** Mở PowerShell và gõ lệnh sau để cấp quyền cho tài khoản hiện tại:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

> [!WARNING]
> **Cạm bẫy 2: Cài đặt thư viện nhưng quên không kích hoạt venv**  
> Nếu terminal chưa hiện tiền tố `(.venv)` ở đầu dòng lệnh, mọi lệnh `pip install` sẽ cài thư viện thẳng vào môi trường Global của Windows. Hãy luôn để ý dấu nhắc lệnh trước khi gõ `pip install`!

> [!NOTE]
> **Cạm bẫy 3: Đẩy cả thư mục `.venv` lên GitHub / Git repository**  
> Thư mục `.venv` chứa hàng nghìn file nhị phân của riêng máy tính bạn, dung lượng có thể lên đến hàng trăm MB.  
> **Quy tắc vàng:** Luôn thêm `.venv/` vào file `.gitignore`, và chỉ đẩy file `requirements.txt` lên Git. Người khác khi tải dự án về chỉ cần chạy:
> ```bash
> python -m venv .venv
> source .venv/bin/activate  # hoặc .venv\Scripts\Activate.ps1
> pip install -r requirements.txt
> ```

---

## 📝 5. Bài Tập Thực Hành Tự Luyện

### Đề bài:
1. Hãy tạo một thư mục thử nghiệm tên là `bai_tap_venv`.
2. Tạo một môi trường ảo có tên `.venv` bên trong thư mục đó.
3. Kích hoạt môi trường ảo, cài đặt thư viện `rich` và xuất danh sách các gói ra file `requirements.txt`.
4. Mở file `requirements.txt` và ghi nhận phiên bản của thư viện vừa cài.
5. Hủy kích hoạt (`deactivate`) môi trường ảo.

<details>
<summary>👉 Bấm vào đây để xem đáp án gợi ý</summary>

```bash
# 1. Tạo và di chuyển vào thư mục
mkdir bai_tap_venv
cd bai_tap_venv

# 2. Tạo venv
python -m venv .venv

# 3. Kích hoạt (trên Windows PowerShell)
.venv\Scripts\Activate.ps1

# Cài đặt thư viện rich
pip install rich

# Xuất danh sách gói
pip freeze > requirements.txt

# 4. Đọc file requirements.txt
Get-Content requirements.txt

# 5. Thoát môi trường ảo
deactivate
```
</details>

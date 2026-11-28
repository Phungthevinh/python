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

## 🛠️ 2. Cài Đặt Python 3.15 & Bảng Cú Pháp Quản Lý Môi Trường Ảo

### 2.1. Cài đặt Python 3.15 trên Windows / macOS / Linux (Chuẩn 2026)
- **Windows — Python Install Manager (`pymanager` / `py`, PEP 773)**: Từ Python 3.14–3.15, cộng đồng Python khuyến nghị dùng **Python Install Manager** (phân phối qua MSIX / Microsoft Store hoặc trang chủ `python.org`), thay thế dần trình cài đặt `.exe` cũ và giải quyết triệt để xung đột `PATH`:
  ```powershell
  # Cài đặt và quản lý nhiều phiên bản Python song song bằng lệnh py
  py install 3.15
  py list
  py -3.15 --version
  ```
- **Công cụ hiện đại tất-cả-trong-một — `uv` (Astral)**: Viết bằng Rust, nhanh gấp 10–100 lần `pip`, thay thế đồng thời `pip`, `venv`, `pyenv` và `pipx`:
  ```powershell
  # Cài đặt uv trên Windows PowerShell:
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

  # Cài Python 3.15, khởi tạo dự án, thêm thư viện và chạy không cần kích hoạt thủ công:
  uv python install 3.15
  uv init my_project && cd my_project
  uv add rich
  uv run python main.py
  ```

### 2.2. Quy trình tiêu chuẩn với `venv` & `pip` (tích hợp sẵn trong Python)

| Thao tác | Cú pháp chuẩn (`venv` / `pip`) | Cú pháp hiện đại (`uv`) | Mục đích |
| :--- | :--- | :--- | :--- |
| **Kiểm tra phiên bản** | `python --version` hoặc `py --version` | `uv python list` | Xác nhận Python đã cài đặt thành công |
| **Tạo môi trường ảo** | `python -m venv .venv` | `uv venv` | Tạo thư mục `.venv` cách ly độc lập |
| **Kích hoạt (PowerShell)** | `.venv\Scripts\Activate.ps1` | *(Không bắt buộc nếu dùng `uv run`)* | Bật môi trường ảo trên PowerShell |
| **Kích hoạt (CMD)** | `.venv\Scripts\activate.bat` | *(Không bắt buộc nếu dùng `uv run`)* | Bật môi trường ảo trên Command Prompt |
| **Kích hoạt (macOS / Linux)** | `source .venv/bin/activate` | *(Không bắt buộc nếu dùng `uv run`)* | Bật môi trường ảo trên Bash / Zsh |
| **Cài đặt gói thư viện** | `pip install <tên_gói>` | `uv add <tên_gói>` (hoặc `uv pip install`) | Tải gói từ PyPI vào riêng `.venv` |
| **Xuất danh sách thư viện** | `pip freeze > requirements.txt` | Tự động quản lý qua `pyproject.toml` & `uv.lock` | Lưu danh sách gói để chia sẻ dự án |
| **Cài đặt từ danh sách** | `pip install -r requirements.txt` | `uv sync` (hoặc `uv pip install -r requirements.txt`) | Cài đặt lại toàn bộ gói trên máy khác |
| **Hủy kích hoạt (Thoát)** | `deactivate` | *(Không cần nếu dùng `uv run`)* | Trở về môi trường dòng lệnh thông thường |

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
Get-Content requirements.txt   # Trên Windows PowerShell (macOS/Linux dùng: cat requirements.txt)
# Output hiển thị: rich==14.x.x (phiên bản mới nhất kèm các phụ thuộc markdown-it-py, pygments...)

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

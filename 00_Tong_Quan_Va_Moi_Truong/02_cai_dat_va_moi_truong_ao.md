# ⚙️ BÀI 02: CÀI ĐẶT VÀ THIẾT LẬP MÔI TRƯỜNG LẬP TRÌNH CHUẨN

---

## 1. Kiểm Tra Cài Đặt Python
Mở Terminal / PowerShell và thực thi lệnh:
```bash
python --version
# hoặc
py --version
```
Nếu màn hình hiển thị `Python 3.15.x`, bạn đã sẵn sàng!

---

## 2. Vì Sao Phải Dùng Môi Trường Ảo (Virtual Environment)?
Trong thực tế, mỗi dự án Python có thể yêu cầu các phiên bản thư viện khác nhau (ví dụ: Dự án A dùng Django 4.2, Dự án B dùng Django 5.1). Nếu cài đặt tất cả vào môi trường gốc toàn cục (Global), xung đột phiên bản (`Dependency Hell`) chắc chắn sẽ xảy ra.

**Môi trường ảo (venv)** tạo ra một thư mục cách ly hoàn toàn, chứa:
- Bản sao độc lập của thông dịch viên Python.
- Thư mục `site-packages` riêng để lưu trữ các thư viện cài qua `pip`.

---

## 3. Các Bước Tạo & Kích Hoạt Môi Trường Ảo

### Bước 1: Khởi tạo thư mục môi trường ảo
Tại thư mục gốc dự án của bạn:
```bash
# Cú pháp chuẩn với module venv tích hợp sẵn
python -m venv .venv
```

### Bước 2: Kích hoạt môi trường ảo (Activate)
- **Trên Windows (PowerShell)**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
  *(Nếu gặp lỗi UnauthorizedAccess trên PowerShell, mở quyền bằng: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`)*

- **Trên Windows (Command Prompt - CMD)**:
  ```cmd
  .venv\Scripts\activate.bat
  ```

- **Trên macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

Khi kích hoạt thành công, dấu nhắc lệnh terminal sẽ có tiền tố `(.venv)` ở đầu dòng.

### Bước 3: Cài đặt và quản lý thư viện
```bash
# Cập nhật pip lên bản mới nhất
python -m pip install --upgrade pip

# Cài đặt thư viện bất kỳ
pip install requests rich

# Xuất danh sách thư viện đã cài đặt ra file cấu hình
pip freeze > requirements.txt

# Cài đặt toàn bộ thư viện từ file requirements.txt
pip install -r requirements.txt
```

### Bước 4: Hủy kích hoạt khi kết thúc làm việc
```bash
deactivate
```


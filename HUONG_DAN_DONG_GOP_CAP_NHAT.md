# 🔄 HƯỚNG DẪN CẬP NHẬT TÍNH NĂNG VÀ PHIÊN BẢN PYTHON MỚI
> Tài liệu quy chuẩn kỹ thuật nhằm bảo trì, mở rộng và bổ sung kiến thức khi Python ra mắt các phiên bản mới (ví dụ: Python 3.16, 3.17,...) mà không làm phá vỡ kiến trúc học phần sẵn có.

---

## 🎯 1. Nguyên Tắc Thiết Kế Mở (Open/Closed Principle)
Học phần này được thiết kế theo nguyên tắc:
1. **Bảo tồn tính tương thích (Backward Compatibility)**: Các bài học từ `01_Co_Ban_Core_Syntax/` đến `07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem/` phản ánh các quy chuẩn nền tảng vững chắc và cú pháp chuẩn ổn định qua thời gian.
2. **Khu biệt hóa cập nhật (Version Isolation)**: Mọi thay đổi đột phá hoặc tính năng mới của từng phiên bản được đóng gói trong thư mục:
   `08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/`
3. **Tiêu chuẩn hóa định dạng cặp file `.md` + `.py`**: Mọi bài học mới đều phải có **đồng thời** 1 file lý thuyết `.md` chuẩn 5 phần (khái niệm đời thực, cú pháp/so sánh, ví dụ Input/Output, cạm bẫy, bài tập có đáp án trong `<details>`) và 1 file mã nguồn `.py` chạy độc lập.

---

## 🛠️ 2. Quy Trình 4 Bước Thêm Tính Năng Của Phiên Bản Mới

### Bước 1: Tạo cặp file `.py` (từ Template) và `.md` (chuẩn 5 phần)
Trong thư mục `08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/`, đã có sẵn file mẫu `TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py`. Sao chép file này và tạo kèm file lý thuyết `.md` cùng tên:

- **Windows (PowerShell):**
  ```powershell
  Copy-Item 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py `
            08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
  New-Item  08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.md -ItemType File
  ```
- **macOS / Linux (Bash):**
  ```bash
  cp 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py \
     08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
  touch 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.md
  ```

### Bước 2: Điền nội dung theo cấu trúc chuẩn
1. **File `.md` chuẩn 5 phần**:
   - Phần 1: *Khái niệm & Tại sao cần tính năng này?* (số hiệu PEP, vấn đề của cú pháp cũ).
   - Phần 2: *Cú pháp & Bảng so sánh cũ vs mới*.
   - Phần 3: *Ví dụ thực tế kèm INPUT & OUTPUT chính xác*.
   - Phần 4: *Cạm bẫy & Lưu ý tương thích phiên bản*.
   - Phần 5: *Bài tập tự luyện có đáp án bọc trong `<details>`*.
2. **File `.py` chạy độc lập có Input & Output**:
   ```python
   def demo_tinh_nang_moi():
       """
       === BÀI TOÁN MINH HỌA ===
       INPUT: [Mô tả dữ liệu đầu vào]
       OUTPUT: [Kết quả mong đợi]
       """
       print("\n" + "=" * 50)
       print("DEMO: [Tên tính năng mới]")
       print("--- INPUT ---")
       ...
       print("--- OUTPUT ---")
       ...
       print("=" * 50)
   ```

### Bước 3: Cập nhật CHANGELOG, Chỉ mục & Sổ tay cú pháp
1. Mở [CHANGELOG_PYTHON_VERSIONS.md](08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/CHANGELOG_PYTHON_VERSIONS.md) và thêm bảng tổng hợp các PEP quan trọng của phiên bản mới.
2. Thêm liên kết tới cặp file `.md` và `.py` mới vào bảng danh mục trong [README.md](README.md) và [INDEX_TRA_CUU_NHANH.md](INDEX_TRA_CUU_NHANH.md).
3. Nếu phiên bản mới bổ sung cú pháp cốt lõi thường dùng, cập nhật tóm tắt vào [SO_TAY_CU_PHAP_PYTHON_315.md](SO_TAY_CU_PHAP_PYTHON_315.md).

### Bước 4: Kiểm thử thực thi & chất lượng mã nguồn
Chạy file vừa tạo với cờ cảnh báo mặc định và bộ công cụ chuẩn (đã học ở Mô-đun 07):
```bash
python -W default 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
ruff check 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
ruff format --check 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
mypy 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
```
*(Nếu bài học có viết unit test, chạy thêm `pytest`.)*
Đảm bảo kết quả in ra terminal sạch sẽ, không có cảnh báo (`DeprecationWarning`, `ResourceWarning`, `SyntaxWarning`), không tạo tệp rác và không có lỗi (`Zero Error`).

---

## 📋 3. Bảng Kiểm Tra Chất Lượng (Quality Checklist)
Trước khi hoàn tất việc thêm bài học mới:
- [ ] Có đủ cặp file `.md` (chuẩn 5 phần) và `.py` (chạy độc lập, không block `input()`).
- [ ] File `.py` có tiêu đề rõ ràng, mô tả mục đích, phiên bản Python tối thiểu và khối kiểm tra phiên bản:
  ```python
  import sys
  if sys.version_info < (3, 16):
      print("Bài học này yêu cầu Python 3.16 trở lên!")
  ```
- [ ] Có đầy đủ phần in **INPUT** và **OUTPUT** rõ ràng, khớp 100% giữa file `.md` và kết quả chạy `.py`.
- [ ] Vượt qua kiểm tra `python -W default`, `ruff check`, `ruff format --check` và `mypy` (hoặc `ty` / `pyrefly`).
- [ ] Đã cập nhật liên kết trong `README.md`, `INDEX_TRA_CUU_NHANH.md`, `CHANGELOG_PYTHON_VERSIONS.md` và `SO_TAY_CU_PHAP_PYTHON_315.md` (nếu có cú pháp mới).

# 🔄 HƯỚNG DẪN CẬP NHẬT TÍNH NĂNG VÀ PHIÊN BẢN PYTHON MỚI
> Tài liệu quy chuẩn kỹ thuật nhằm bảo trì, mở rộng và bổ sung kiến thức khi Python ra mắt các phiên bản mới (ví dụ: Python 3.16, 3.17,...) mà không làm phá vỡ kiến trúc học phần sẵn có.

---

## 🎯 1. Nguyên Tắc Thiết Kế Mở (Open/Closed Principle)
Học phần này được thiết kế theo nguyên tắc:
1. **Bảo tồn tính tương thích (Backward Compatibility)**: Các bài học từ `01_Co_Ban_Core_Syntax/` đến `07_Kiem_Thu_Va_Ky_Thuat_Phan_Mem/` phản ánh các quy chuẩn nền tảng vững chắc và cú pháp chuẩn ổn định qua thời gian.
2. **Khu biệt hóa cập nhật (Version Isolation)**: Mọi thay đổi đột phá hoặc tính năng mới của từng phiên bản được đóng gói trong thư mục:
   `08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/`
3. **Tiêu chuẩn hóa định dạng**: Mọi bài học mới hoặc cập nhật đều phải có đầy đủ phần giải thích lý thuyết, mã nguồn thực thi, ví dụ **Input** và **Output**.

---

## 🛠️ 2. Quy Trình 4 Bước Thêm Tính Năng Của Phiên Bản Mới

### Bước 1: Sao chép file mẫu Template
Trong thư mục `08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/`, đã có sẵn file mẫu `TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py`.
Sao chép file này và đổi tên theo phiên bản mới, ví dụ:
```bash
cp 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/TEMPLATE_CAP_NHAT_PHIEN_BAN_MOI.py \
   08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
```

### Bước 2: Điền thông tin theo cấu trúc chuẩn
Cấu trúc bắt buộc của một file cập nhật tính năng gồm:
1. **Thông tin PEP (Python Enhancement Proposal)**: Số hiệu PEP, tên tác giả, trạng thái.
2. **Lý do thay đổi (Motivation)**: Điểm yếu của cú pháp cũ vs giải pháp của cú pháp mới.
3. **Hàm minh họa có Input & Output**:
   ```python
   def demo_tinh_nang_moi():
       """
       === BÀI TOÁN MINH HỌA ===
       INPUT: [Mô tả dữ liệu đầu vào]
       OUTPUT: [Kết quả mong đợi]
       """
       print("\n" + "="*50)
       print("DEMO: [Tên tính năng mới]")
       print("--- INPUT ---")
       ...
       print("--- OUTPUT ---")
       ...
       print("="*50)
   ```

### Bước 3: Cập nhật CHANGELOG và Chỉ mục tra cứu
1. Mở file `08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/CHANGELOG_PYTHON_VERSIONS.md`.
2. Thêm một mục phiên bản mới với bảng tổng hợp các PEPs quan trọng.
3. Thêm các từ khóa mới vào file `INDEX_TRA_CUU_NHANH.md`.

### Bước 4: Kiểm thử tính thực thi
Chạy file vừa tạo với thông dịch viên Python của phiên bản tương ứng:
```bash
python 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap/03_tinh_nang_python_316.py
```
Đảm bảo kết quả in ra terminal sạch sẽ, không có cảnh báo (`DeprecationWarning`) và không có lỗi (`Zero Error`).

---

## 📋 3. Bảng Kiểm Tra Chất Lượng (Quality Checklist)
Trước khi hoàn tất việc thêm bài học mới:
- [ ] File có tiêu đề rõ ràng, mô tả mục đích và phiên bản Python tối thiểu yêu cầu.
- [ ] Có khối code kiểm tra phiên bản:
  ```python
  import sys
  if sys.version_info < (3, 16):
      print("Bài học này yêu cầu Python 3.16 trở lên!")
  ```
- [ ] Có đầy đủ phần in **INPUT** và **OUTPUT** rõ ràng khi chạy trực tiếp.
- [ ] Tuân thủ chuẩn định dạng mã nguồn PEP 8.
- [ ] Đã thêm liên kết vào `README.md` và `INDEX_TRA_CUU_NHANH.md`.


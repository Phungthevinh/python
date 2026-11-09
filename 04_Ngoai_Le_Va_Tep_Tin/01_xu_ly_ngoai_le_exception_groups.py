"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 01_xu_ly_ngoai_le_exception_groups.py
Tags: #exceptions #try_except #exception_groups #except_star #pep654 #add_note
Cấp độ: Trung cấp đến Nâng cao
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Thành thạo chu trình đầy đủ: `try - except - else - finally`.
2. Định nghĩa Custom Exception chuyên nghiệp.
3. Sử dụng tính năng `add_note()` (PEP 678) để gắn thêm ngữ cảnh chẩn đoán lỗi.
4. Làm chủ `ExceptionGroup` và cú pháp `except*` (PEP 654) để xử lý nhiều lỗi đồng thời.
"""


class DuLieuKhongHopLeError(Exception):
    """Ngoại lệ tự tạo cho dữ liệu nghiệp vụ không hợp lệ."""
    pass


def xu_ly_chia_so(a: float, b: float) -> str:
    """
    Minh họa try - except - else - finally.
    """
    try:
        ket_qua = a / b
    except ZeroDivisionError as e:
        e.add_note("Gợi ý: Mẫu số b phải khác 0 để thực hiện phép chia!")
        return f"Bắt lỗi: {type(e).__name__} - {e} (Ghi chú: {e.__notes__})"
    else:
        # Chạy khi KHÔNG có ngoại lệ xảy ra
        return f"Phép tính thành công: {a} / {b} = {ket_qua}"
    finally:
        # Luôn luôn chạy dù thành công hay có lỗi (dùng dọn dẹp tài nguyên)
        pass


def demo_exception_groups() -> None:
    """
    Minh họa ExceptionGroup và except* (PEP 654).
    Khi chạy tác vụ đồng thời, nhiều lỗi có thể nổ ra cùng lúc.
    """
    print("\n--- 2. EXCEPTION GROUP VÀ CÚ PHÁP EXCEPT* (PEP 654) ---")
    
    # Tạo một nhóm nhiều lỗi xảy ra đồng thời
    nhom_loi = ExceptionGroup(
        "Lỗi tổng hợp trong tiến trình xử lý mạng",
        [
            ValueError("Tham số cổng mạng port=-1 không hợp lệ"),
            TypeError("Dữ liệu payload phải là dạng bytes"),
            ValueError("Địa chỉ IP 999.999.999 không tồn tại"),
        ]
    )

    print("--- INPUT ---: Phát sinh một ExceptionGroup chứa 2 lỗi ValueError và 1 lỗi TypeError")
    print("--- OUTPUT ---:")
    try:
        raise nhom_loi
    except* ValueError as eg:
        # except* sẽ bóc tách riêng các lỗi kiểu ValueError trong nhóm
        print(f"  * [Đã tóm được {len(eg.exceptions)} lỗi ValueError]:")
        for err in eg.exceptions:
            print(f"     -> {err}")
    except* TypeError as eg:
        # Bóc tách riêng các lỗi kiểu TypeError
        print(f"  * [Đã tóm được {len(eg.exceptions)} lỗi TypeError]:")
        for err in eg.exceptions:
            print(f"     -> {err}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 04_01: XỬ LÝ NGOẠI LỆ VÀ EXCEPTION GROUPS TRONG PYTHON")
    print("=" * 70)

    # 1. Chu trình try-except-else-finally
    print("\n--- 1. CHU TRÌNH TRY - EXCEPT - ELSE - FINALLY VÀ ADD_NOTE ---")
    print("--- INPUT ---: Thực hiện phép chia (10 / 2) và (10 / 0)")
    print("--- OUTPUT ---:")
    print(f"  Case 1 (Hợp lệ): {xu_ly_chia_so(10, 2)}")
    print(f"  Case 2 (Chia 0) : {xu_ly_chia_so(10, 0)}")

    # 2. Exception Groups
    demo_exception_groups()

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


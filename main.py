class HocSinh:
    def __init__(self, ten: str, diem: float):
        # self.ten: Thuộc tính của riêng học sinh này
        # ten: Biến tham số người dùng truyền vào
        self.ten = ten
        self.diem = diem



hs1 = HocSinh("An", 9.5)
hs2 = HocSinh("Bình", 7.0)


print(hs1.ten, hs1.diem)  # "An"   (Python đọc ô nhớ của hs1)
print(hs2.ten)  # "Bình" (Python đọc ô nhớ của hs2)
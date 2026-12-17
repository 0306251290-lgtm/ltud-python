diem_1 = float(input())
diem_2 = float(input())
diem_3 = float(input())


def tinh_diem_trung_binh(a,b,c):
    return (a + b + c) / 3
diem_tb=tinh_diem_trung_binh(diem_1, diem_2, diem_3)

def du_dieu_kien(diem_1, diem_2, diem_3):
    trung_binh = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
    return trung_binh >= 5 and min(diem_1, diem_2, diem_3) >= 3

print(f"{tinh_diem_trung_binh(diem_1, diem_2, diem_3):.2f}")
if du_dieu_kien(diem_1, diem_2, diem_3):
    print("Đạt")
else:
    print("Chưa đạt")

diem_1 = float(input())
diem_2 = float(input())
diem_3 = float(input())


def tinh_diem_trung_binh(a,b,c):
    return (a + b + c) / 3
diem_tb=tinh_diem_trung_binh(diem_1, diem_2, diem_3)

if(diem_tb < 5):
    print("Chua Dat")
else:
    print("Dat")

def du_dieu_kien(a,b,c):
    return diem_tb >= 5 and min 
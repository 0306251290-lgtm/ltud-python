import math
--1
def la_hinh_thang_can(a,b,c):
    if a > b > 0 and c > (a - b)/ 2:
        return True
    else:
        return False

--2
def tinh_hinh_thang_can(a,b,c):
    P = a + b + (2*c) 
    H = math.isqrt(c**2 - ((a - b / 2))**2)
    S = (a+b) * H / 2
    return tinh_hinh_thang_can(a,b,c)

--3
def tinh_chi_phi(chu_vi, dien_tich, gia_vien = 40000, gia_gach = 90000):
    lam_vien = dien_tich * gia_vien
    lat_gach =  dien_tich * gia_gach
    tong_chi_phi = lam_vien + lat_gach

dayA = int(input("Nhập đáy a: "))
dayB = int(input("Nhập đáy b: "))
canhC = int(input("Nhập cạnh c: "))
print(la_hinh_thang_can(dayA,dayB,canhC))
print(tinh_hinh_thang_can(dayA,dayB,canhC))
print(tinh_chi_phi(dayA,dayB,canhC))
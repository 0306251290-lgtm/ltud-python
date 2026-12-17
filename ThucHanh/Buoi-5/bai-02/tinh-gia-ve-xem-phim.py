def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 50 / 100
    elif tuoi >= 60:
        return gia_goc * 70 / 100
    else:
        return gia_goc


tuoi = int(input())
gia_moi = int(input())

print(f"{tinh_gia_ve(tuoi):.0f}")
print(f"{tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi):.0f}")
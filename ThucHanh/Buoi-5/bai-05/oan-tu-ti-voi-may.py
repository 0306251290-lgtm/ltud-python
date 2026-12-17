
import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif ((nguoi == "keo" and may == "bao")
          or (nguoi == "bao" and may == "bua")
          or (nguoi == "bua" and may == "keo")):
        return "Thắng"
    else:
        return "Thua"


nguoi = input()

if nguoi in ["keo", "bua", "bao"]:
    may = may_chon()
    print(f"Máy chọn: {may}")
    print(xac_dinh_ket_qua(nguoi, may))
else:
    print("Không hợp lệ")

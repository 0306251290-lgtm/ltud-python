try:
    n = int(input("Nhập số nguyên dương có ba chữ số: "))
    if n < 100 or n > 999:
        print("Dữ liệu không hợp lệ!")
    else:
        hang_tram = n // 100
        hang_chuc = (n // 10) % 10
        hang_don_vi = n % 10

        so_dao_nguoc = hang_don_vi * 100 + hang_chuc * 10 + hang_tram
        tong = hang_tram + hang_chuc + hang_don_vi

        print(so_dao_nguoc)
        print(tong)

        if n == so_dao_nguoc:
            print("True")
        else:
            print("False")
        
        if n == hang_tram**3 + hang_chuc**3 + hang_don_vi**3:
            print("True")
        else:
            print("False")
except ValueError:
    print("Dữ liệu không hợp lệ")



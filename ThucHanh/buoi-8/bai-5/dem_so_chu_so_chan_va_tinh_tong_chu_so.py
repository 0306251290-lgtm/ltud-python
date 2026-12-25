def thong_ke_chu_so(n):
    if n == 0:
        return 1, 0
    so_chan = 0
    tong = 0
    while n > 0:
        chu_so = n % 10
        if chu_so % 2 == 0:
            so_chan += 1
        tong += chu_so
        n //= 10
    return so_chan, tong


n = int(input())
so_chan, tong = thong_ke_chu_so(n)
print(so_chan)
print(tong)

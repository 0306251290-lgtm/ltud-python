m = int(input())
n = int(input())
so_chon = int(input())
for _ in range(n - 1):
    x = int(input())
    if abs(x - m) < abs(so_chon - m):
        so_chon = x
print(so_chon)
print(abs(so_chon - m))
n = int(input())
co_cap = False
for a in range(1, n):
    for b in range(a + 1, n):
        if a + b == n:
            print(a, b)
            co_cap = True
if not co_cap:
    print("Khong co")

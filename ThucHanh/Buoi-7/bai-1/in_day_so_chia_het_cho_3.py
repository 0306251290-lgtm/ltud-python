n = int(input())

if n < 3:
    print("Khong co")
else:
    for i in range(3, n + 1, 3):
        print(i, end=" " if i + 3 <= n else "\n")

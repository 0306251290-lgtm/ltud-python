
a = int(input())
b = int(input())
so = 1

while so % a != 0 or so % b != 0:
    so += 1

print(so)
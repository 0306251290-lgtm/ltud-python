n = int(input())
dem = 1

while n >= 10:
    n //= 10
    dem += 1

print(dem)

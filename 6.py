n = int(input())
k = 0
while n > 0:
    h = n%10
    k += h
    n = n // 10
print(k)
    
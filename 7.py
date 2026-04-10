n = int(input())
k = 0
h = 0
while n > 0:
    e = n % 10
    if e % 2 == 0:
        k += 1
    else :
        h += 1
    n = n // 10
print(k,h)
        


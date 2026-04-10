A = float(input())
n = 1
S = 0 
while S <= A:
    #n = n**(-1)
    S += 1/n
    n += 1
    print(n)
print(n,S)
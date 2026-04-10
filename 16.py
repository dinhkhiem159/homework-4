s = input()

upper = lower = digit = 0

for ch in s:
    if 'A' <= ch <= 'Z':
        upper += 1
    elif 'a' <= ch <= 'z':
        lower += 1
    elif '0' <= ch <= '9':
        digit += 1

print("Chữ hoa:", upper)
print("Chữ thường:", lower)
print("Chữ số:", digit)
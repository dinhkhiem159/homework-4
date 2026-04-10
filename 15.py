s = input()

num = ""
total = 0

for ch in s:
    if ch == ',':
        total += int(num)
        num = ""
    elif ch != ' ':
        num += ch

total += int(num)

print(total)
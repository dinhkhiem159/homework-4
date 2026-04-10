max_num = None
min_num = None

while True:
    n = int(input("Nhập số: "))
    if n == -1:
        break
    
    if max_num is None or n > max_num:
        max_num = n
    if min_num is None or n < min_num:
        min_num = n

print("Số lớn nhất:", max_num)
print("Số nhỏ nhất:", min_num)
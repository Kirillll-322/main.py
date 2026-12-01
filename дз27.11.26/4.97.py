a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))

if a > b and a > c:
    max_pos = 1
elif b > a and b > c:
    max_pos = 2
else:
    max_pos = 3

if a < b and a < c:
    min_pos = 1
elif b < a and b < c:
    min_pos = 2
else:
    min_pos = 3

if (a > b and a < c) or (a < b and a > c):
    mid_pos = 1
elif (b > a and b < c) or (b < a and b > c):
    mid_pos = 2
else:
    mid_pos = 3

names = {1: "первое", 2: "второе", 3: "третье"}
print("а) Самое большое:", names[max_pos])
print("б) Самое маленькое:", names[min_pos])
print("в) Среднее:", names[mid_pos])
s = input("Введите числа через пробел: ")
new_s = s.split()
s_int = [int(x) for x in new_s]
result = []

for i in range(len(s_int)):
    if s_int[i] % 2 == 0:
        result.append(s_int[i])
print(result)
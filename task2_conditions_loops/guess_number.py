from random import randint

n = randint(1, 100)
cnt = 0

while True:
    s = int(input("Введите число: "))
    cnt += 1
    if s > n:
        print("Меньше")
    elif s < n:
        print("Больше")
    else:
        print(f"Ты угадал за {cnt} попыток")
        break
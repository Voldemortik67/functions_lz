def chetnost(num):#функция проверяет остаток от деления на 2
    if num % 2 == 0:
        return True
    else:
        return False

a = int(input("Введите целое число: "))

if a == 0:
    print("0 является четным числом")
elif chetnost(a):
    print("Число", a, "четное")
else:
    print("Число", a, "нечетное")
def check_prime(num):# простое число делится только на 1 и само на себя
    if num < 2:
        return False
    for i in range(2, num):# проверяем делители от 2 до самого числа
        if num % i == 0:
            return False
    return True

a = int(input("Введите целое число: "))

if check_prime(a):
    print("Число", a, "простое")
else:
    print("Число", a, "не является простым")
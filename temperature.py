
def temperatura(celsius):#перевод из Цельсия в Фаренгейты по формуле
    a = (celsius * 9 / 5) + 32
    return a

c = float(input("Введите температуру в градусах Цельсия: "))

f = temperatura(c)
print(c, "градусов Цельсия — это", round(f, 1), "градусов Фаренгейта")

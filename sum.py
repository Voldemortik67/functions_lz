def summa(numbers):
  total = 0
  for num in numbers:
    total = total + num
  return total

text = input('Введите числа через пробел: ')
words = text.split()# Получаем список строк

nums = []# Превращаем каждую строку в число и складываем в новый список
for w in words:
  nums.append(float(w))

resultat = summa(nums)
print('Сумма чисел в списке:', resultat)
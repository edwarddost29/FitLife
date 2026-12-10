

print('Здравствуйте! \nЭто FitLife - Ваш персональный помощник!')
user_name = input('Как Вас зовут? ')
formatted_name = user_name.title()
print(f'Приятно познакомиться, {formatted_name}!')
user_age = int(input('Сколько Вам лет? '))

user_weight = float(input('Введите вес в кг используя точку (60.3): '))
user_height = float(input('Введите рост в метрах используя точку (1.75): '))

bmi = round(user_weight / (user_height ** 2), 1)
water_needed = round(((user_weight * 30) / 1000), 1)

print(f'Отчет для пользователя: {formatted_name}, {user_age} лет.')
print(f'Ваш Индекс Массы Тела: {bmi}')
print(f'Рекомендуемая норма воды: {water_needed} л. в день')

print("Расчет окончен. Будьте здоровы!")

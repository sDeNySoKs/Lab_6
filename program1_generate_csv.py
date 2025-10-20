import csv
import random
from faker import Faker
from datetime import datetime

# Ініціалізуємо Faker для української локалізації
fake = Faker('uk_UA')

# Списки українських імен по батькові, оскільки Faker їх не генерує
male_patronymics = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Васильович",
    "Сергійович", "Андрійович", "Дмитрович", "Володимирович", "Ярославович"
]
female_patronymics = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Василівна",
    "Сергіївна", "Андріївна", "Дмитрівна", "Володимирівна", "Ярославівна"
]

headers = [
    "Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження",
    "Посада", "Місто", "Адреса", "Телефон", "Email"
]

employees = []
for _ in range(500):
    if random.random() < 0.6:
        gender = "Чоловік"
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        patronymic = random.choice(male_patronymics)
    else:
        gender = "Жінка"
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        patronymic = random.choice(female_patronymics)

    start_date = datetime(1938, 1, 1)
    end_date = datetime(2008, 12, 31)
    birth_date = fake.date_between(start_date=start_date, end_date=end_date).strftime('%Y-%m-%d')

    employee_data = [
        last_name,
        first_name,
        patronymic,
        gender,
        birth_date,
        fake.job(),
        fake.city(),
        fake.address(),
        fake.phone_number(),
        fake.email()
    ]
    employees.append(employee_data)

filename = 'Employees.csv'
with open(filename, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(employees)

print(f"Дані успішно згенеровано та збережено у файл '{filename}'.")
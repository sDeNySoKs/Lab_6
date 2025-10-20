import pandas as pd
from datetime import datetime

try:
    # Зчитуємо дані
    df = pd.read_csv('Employees.csv')
    print("OK: Файл 'Employees.csv' успішно прочитано.")

    # --- 1. Вивід кількості співробітників чоловічої і жіночої статі ---
    gender_counts = df['Стать'].value_counts()
    print("\n--- Загальна кількість співробітників за статтю ---")
    print(gender_counts)
    print("--------------------------------------------------")

    # --- 2. Вивід кількості співробітників, у яких ДН в поточному місяці ---
    df['Дата народження'] = pd.to_datetime(df['Дата народження'])
    current_month = datetime.now().month
    birthday_this_month = df[df['Дата народження'].dt.month == current_month]
    print(f"\nКількість співробітників з ДН в цьому місяці: {len(birthday_this_month)}")
    print("--------------------------------------------------")

    # --- 3. Розрахунок віку та категорі ---
    now = datetime.now()
    df['Вік'] = ((now - df['Дата народження']).dt.days / 365.25).astype(int)
    
    bins = [-1, 17, 45, 70, float('inf')]
    labels = ["younger-18", "18-45", "45-70", "older-70"]
    df['Вікова категорія'] = pd.cut(df['Вік'], bins=bins, labels=labels, right=True)

    # --- 4. Вивід кількості співробітників за статтю в кожній категорії ---
    # Виправлений рядок
    category_gender_counts = df.groupby(['Вікова категорія', 'Стать'], observed=False).size().unstack(fill_value=0)
    print("\n--- Розподіл співробітників за віковими категоріями та статтю ---")
    print(category_gender_counts)
    print("-------------------------------------------------------------")

except FileNotFoundError:
    print("Помилка: файл 'Employees.csv' не знайдено. Спочатку запустіть program1_generate_csv.py.")
except Exception as e:
    print(f"Сталася помилка при аналізі даних: {e}")
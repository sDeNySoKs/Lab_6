import pandas as pd
from datetime import datetime

try:
    df = pd.read_csv('Employees.csv')

    df['Дата народження'] = pd.to_datetime(df['Дата народження'])

    now = datetime.now()
    df['Вік'] = ((now - df['Дата народження']).dt.days / 365.25).astype(int)

    bins = [-1, 17, 45, 70, float('inf')]
    labels = ["younger-18", "18-45", "45-70", "older-70"]
    df['Вікова категорія'] = pd.cut(df['Вік'], bins=bins, labels=labels, right=True)

    # Створюємо XLSX файл для запису
    output_filename = 'Employees_sorted.xlsx'
    with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
        # Записуємо всіх співробітників на аркуш 'all'
        df.to_excel(writer, sheet_name='all', index=False)

        # Створюємо окремі аркуші для кожної вікової категорії
        for category in labels:
            category_df = df[df['Вікова категорія'] == category]
            
            required_columns = ["Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]
            category_df_to_write = category_df[required_columns]
            
            category_df_to_write.to_excel(writer, sheet_name=category, index=False)

    print(f"Програма завершила роботу успішно. Файл '{output_filename}' створено.")

except FileNotFoundError:
    print("Помилка: файл 'Employees.csv' не знайдено. Спочатку запустіть program1_generate_csv.py.")
except Exception as e:
    print(f"Сталася помилка при обробці файлу: {e}")
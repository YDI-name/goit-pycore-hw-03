from datetime import datetime

def get_days_from_today(date: str) -> int:
    try:
        # Перетворюємо рядок у дату та відсікаємо час
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
        
        # Отримуємо поточну дату без часу
        today_date = datetime.today().date()
        
        # Рахуємо різницю у днях
        delta = today_date - target_date
        return delta.days
        
    except ValueError:
        print(f"Помилка: Некоректний формат дати '{date}'. Використовуйте 'РРРР-ММ-ДД'.")
        return None
     
get_day = get_days_from_today('2026-05-28')

print(f"Виведемо скільки днів {get_day}")

from datetime import datetime, timedelta

def get_upcoming_birthdays(users: list) -> list:
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        # 1. Перетворюємо рядок дати у об'єкт date
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        # 2. Визначаємо дату дня народження для поточного року
        birthday_this_year = birthday.replace(year=today.year)
        
        # 3. Якщо день народження цього року вже минув, розглядаємо наступний рік
        if birthday_this_year < today:
            birthday_this_year = birthday.replace(year=today.year + 1)
            
        # 4. Вираховуємо різницю між днем народження та поточним днем
        days_until_birthday = (birthday_this_year - today).days
        
        # 5. Перевіряємо, чи випадає день народження на найближчі 7 днів (0...6 днів)
        if 0 <= days_until_birthday <= 6:
            congratulation_date = birthday_this_year
            
            # 6. Якщо ДН випадає на суботу (5) або неділю (6), переносимо на понеділок
            weekday = congratulation_date.weekday()
            if weekday == 5:    # Субота
                congratulation_date += timedelta(days=2)
            elif weekday == 6:  # Неділя
                congratulation_date += timedelta(days=1)
            
            # 7. Додаємо результат у потрібному форматі рядка '%Y.%m.%d'
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays


# Приклад використання
if __name__ == "__main__":
    users = [
        {"name": "John Doe", "birthday": "1985.01.23"},
        {"name": "Jane Smith", "birthday": "1990.01.27"},
        {"name": "Alice Brown", "birthday": "1995.01.28"},
        {"name": "Bob Marley", "birthday": "1980.01.20"}  # Минулий день народження
    ]

    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming_birthdays)
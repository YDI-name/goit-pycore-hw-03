import re

def normalize_phone(phone_number: str) -> str:
    # Видаляємо всі символи, крім цифр та знака '+'
    sanitized_number = re.sub(r'[^\d+]', '', phone_number.strip())
    
    # Перевіряємо та коригуємо префікс країни
    if sanitized_number.startswith('+380'):
        # Номер уже має правильний міжнародний формат
        return sanitized_number
    elif sanitized_number.startswith('380'):
        # Номер починається з коду країни, але без знака '+'
        return '+' + sanitized_number
    else:
        # Номер починається з коду оператора (наприклад, 050, 067...)
        return '+38' + sanitized_number

# Приклад використання:
raw_numbers = [
    "067\t123 4567",
    "(095) 234-5678\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

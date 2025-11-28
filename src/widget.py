from masks import get_mask_card_number, get_mask_account
from datetime import datetime


def mask_account_card(data: str) -> str:
    """
    Принимает строку с типом и номером карты или счета.
    Пример: 'Visa Platinum 7000792289606361' или 'Счет 73654108430135874305'
    Возвращает строку с замаскированным номером.
    """

    parts = data.split()

    # Номер карты/счета — последний элемент
    number = parts[-1]

    # Тип + название (например 'Visa Platinum' или 'Счет') т.е. все кроме номера
    name = " ".join(parts[:-1])

    # Определяем, что маскировать — карту или счет
    if name.lower() == "счет":
        masked = get_mask_account(number)       # функция из masks.py
    else:
        masked = get_mask_card_number(number)   # функция из masks.py

    return f"{name} {masked}"


def get_date(date_str: str) -> str:
    """
    Преобразует '2024-03-11T02:26:18.671407' → '11.03.2024'
    """
    dt = datetime.fromisoformat(date_str)
    return dt.strftime("%d.%m.%Y")


#Проверка функции mask_account_card

#print(mask_account_card("Visa Platinum 7000792289606361")) #Visa Platinum 7000 79** **** 6361
#print(mask_account_card("Maestro 1596837868705199")) #Maestro 1596 83** **** 5199
#print(mask_account_card("MasterCard 7158300734726758")) #MasterCard 7158 30** **** 6758
#print(mask_account_card("Visa Classic 6831982476737658")) #Visa Classic 6831 98** **** 7658
#print(mask_account_card("Visa Platinum 8990922113665229")) #Visa Platinum 8990 92** **** 5229
#print(mask_account_card("Visa Gold 5999414228426353")) #Visa Gold 5999 41** **** 6353
#print(mask_account_card("Счет 64686473678894779589")) #Счет **9589
#print(mask_account_card("Счет 35383033474447895560")) #Счет **5560
#print(mask_account_card("Счет 73654108430135874305")) #Счет **4305

#Проверка функции get_date
#print(get_date("2024-03-11T02:26:18.671407")) #11.03.2024
#print(get_date("2020-01-01T10:00:00")) #01.01.2020
#print(get_date("1999-12-31T23:59:59")) #31.12.1999


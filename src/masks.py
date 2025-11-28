def get_mask_card_number(card_number: str) -> str:
    """Функция принимает на вход номер карты и возвращает ее маску"""
    masked = card_number[:6] + "*" * (len(card_number) - 10) + card_number[-4:]
    return " ".join(masked[i: i + 4] for i in range(0, len(masked), 4))


#print(get_mask_card_number("7000792289606361"))


def get_mask_account(account_number: str) -> str:
    """Функция принимает на вход номер счета и возвращает его маску"""
    masked_accound = "**" + account_number[-4:]
    return masked_accound


#print(get_mask_account("73654108430135874305"))

import re
import secrets
import string


SYMBOLS = "!@#$%"

PATTERN = r"(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%])[A-Za-z0-9!@#$%]{8,20}"


def check_password(password):
    return re.fullmatch(PATTERN, password) is not None


def generate_password(length=12):
    if type(length) is not int or length < 8 or length > 20:
        raise ValueError("Длина должна быть целым числом от 8 до 20.")

    characters = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SYMBOLS),
    ]
    alphabet = string.ascii_letters + string.digits + SYMBOLS
    for _ in range(length - 4):
        characters.append(secrets.choice(alphabet))

    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


def main():
    print("Проверка и генерация паролей")
    print("Хороший пароль: 8-20 символов, маленькая и большая латинские")
    print("буквы, цифра и спецсимвол из !@#$%. Другие символы запрещены.")

    while True:
        try:
            print("\n1. Проверить пароль")
            print("2. Придумать новый пароль")
            print("0. Выход")
            action = input("Выберите действие: ").strip()

            if action == "1":
                password = input("Введите пароль: ")
                if check_password(password):
                    print("Пароль хороший.")
                else:
                    print("Пароль плохой.")
            elif action == "2":
                text = input("Длина от 8 до 20 (Enter — 12): ").strip()
                length = int(text) if text else 12
                password = generate_password(length)
                print("Новый пароль:", password)
                if check_password(password):
                    print("Пароль хороший.")
                else:
                    print("Пароль плохой.")
            elif action == "0":
                break
            else:
                print("Такого пункта нет.")
        except ValueError:
            print("Ошибка: введите целое число от 8 до 20.")
        except (KeyboardInterrupt, EOFError):
            print("\nВыход.")
            break


if __name__ == "__main__":
    main()

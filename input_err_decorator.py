from utils import ERRORS_DICT

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as ve:
            err_key = str(ve).strip()

            if err_key in ERRORS_DICT:
                return ERRORS_DICT[err_key]

            return f"Помилка: {err_key}"

        except IndexError:
            return "Недостатньо аргументів. Введіть ім'я та телефон або інші потрібні дані."

        except KeyError:
            return "Користувача не знайдено."

        except TypeError:
            return "Невірний тип даних або відсутні аргументи."

        except Exception as e:
            return f"Невідома помилка: {e}"

    return inner
from input_err_decorator import input_error
from record import Record
from address_book import AddressBook
from utils import validate_phone

@input_error
def add_contact(args, book: AddressBook):
  name, phone = args
  phone = validate_phone(phone)

  record = book.find(name)
  message = "Contact updated."

  if record is None:
    record = Record(name)
    book.add_record(record)
    message = "Contact added."

  if phone in [p.value for p in record.phones]:
      return f"Телефон {phone} уже існує для контакту {name}."

  if phone:
    record.add_phone(phone)
  return message

@input_error
def delete_contact(args, book):
  name = args[0]
  record = book.find(name)

  if record:
    book.delete(name)
    return f"Контакт {name} видалено."
  return f"Контакт {name} не знайдено."

@input_error
def change_contact(args, book):
  name, old_phone, new_phone = args
  record = book.find(name)
      
  old_phone = validate_phone(old_phone)
  new_phone = validate_phone(new_phone)

  if record:
    record.edit_phone(old_phone, new_phone)
    return "Телефон оновлено"
  return f"Contact {name} not found."

@input_error
def delete_phone_from_contact(args, book):
  name, phone = args
  record = book.find(name)
  phone_to_delete = validate_phone(phone)

  if record:
    if record.remove_phone(phone_to_delete):
      return f"Телефон {phone_to_delete} видалено."
    return f"Телефон {phone_to_delete} не знайдено у {name}."
  return f"Contact {name} not found."

@input_error
def show_phone(args, book):
  name = args[0]

  record = book.find(name)

  if record:
    return f"{name}: {', '.join(p.value for p in record.phones)}"
  return f"Contact {name} not found."

@input_error
def add_birthday(args, book):
  name, birthday_str = args
  record = book.find(name)

  if record:
    record.add_birthday(birthday_str)
    return f"День народження для {name} додано ({birthday_str})."
  else:
    return f"Контакт {name} не знайдено."

@input_error
def show_birthday(args, book):
  name = args[0]
  record = book.find(name)

  if record:
    if record.birthday and record.birthday.value:
      return f"День народження {name}: {record.birthday.value.strftime('%d.%m.%Y')}"
    else:
      return f"Для {name} день народження не вказано."
  else:
    return f"Контакт {name} не знайдено."

@input_error
def birthdays(book):
  upcoming = book.get_upcoming_birthdays()

  if not upcoming:
    return "Немає днів народження на наступному тижні."

  lines = []
  for user in upcoming:
    name = user['name']
    date = user['congratulation_date']
    lines.append(f"{name}: привітати {date}")

  return "\n".join(lines)

def show_all(book):
  if not book.data:
    return "Контакти відсутні"
  lines = []

  for record in book.data.values():
    phones = ", ".join(p.value for p in record.phones) or "немає телефонів"
    birthday = record.birthday.value.strftime("%d.%m.%Y") if record.birthday and record.birthday.value else "не вказано"
    lines.append(f"{record.name.value}: {phones}; День народження: {birthday}")

  return "\n".join(lines)
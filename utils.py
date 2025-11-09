from datetime import datetime, timedelta

NEXT_DAYS_AMOUNT=6

def get_upcoming_birthdays(users):
  current_date = datetime.today().date()
  congratulation_dates_list = []
  target_date = current_date + timedelta(days=NEXT_DAYS_AMOUNT)

  for user in users:
    if not user.get("birthday"):
      continue

    try:
      birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
    except:
      print(f"Некоректний формат дати у {user.get('name')}: {user['birthday']}")
      continue

    birthday_this_year = birthday.replace(year=current_date.year)

    if birthday_this_year < current_date:
      birthday_this_year = birthday_this_year.replace(year=current_date.year + 1)

    if (current_date <= birthday_this_year <= target_date):

      if (birthday_this_year.weekday() == 5):
        birthday_this_year += timedelta(days=2)

      elif (birthday_this_year.weekday() == 6):
        birthday_this_year += timedelta(days=1)

      user_copy = user.copy()
      user_copy['congratulation_date'] = birthday_this_year.strftime('%Y-%m-%d')
      congratulation_dates_list.append(user_copy)

  return congratulation_dates_list

def parse_input(user_input):

  if not user_input or not user_input.strip():
    return ('',)

  parts = user_input.strip().split()
  cmd, *args = parts
  return (cmd.lower(), *args)

def validate_phone(phone: str) -> str:
  phone = phone.strip()
  if not phone.isdigit():
    raise ValueError('wrong_phone_format')
  if len(phone) != 10:
    raise ValueError('wrong_phone_length')

  return phone

ERRORS_DICT = {
    'wrong_phone_format': 'Номер телефону має містити лише цифри.',
    'wrong_phone_length': 'Номер телефону має містити рівно 10 цифр.',
    'invalid_date_format': 'Невірний формат дати. Використовуйте DD.MM.YYYY.',
    'contact_not_found': 'Контакт не знайдено.',
    'birthday_not_found': 'День народження для цього контакту не вказано.',
}
from datetime import datetime
from field import Field

class Name(Field):
  def __init__(self, name):
    super().__init__(name)   

class Phone(Field):
  def __init__(self, phone):
    if not phone.isdigit():
      raise ValueError("wrong_phone_format")
    
    if len(phone) != 10:
      raise ValueError("wrong_phone_length")
    super().__init__(phone)

class Birthday(Field):
  def __init__(self, value):
    try:
      parsed_date = datetime.strptime(value, "%d.%m.%Y")
    except ValueError:
      raise ValueError("invalid_date_format")

    super().__init__(parsed_date)

  def __str__(self):
    return self.value.strftime("%d.%m.%Y")

class Record:
  def __init__(self, name):
      self.name = Name(name)
      self.phones = []
      self.birthday = None

  def __str__(self):
      return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
  
  def add_phone(self, phone):
    try:
      validated_phone = Phone(phone)
      self.phones.append(validated_phone)
    except ValueError as e:
      raise ValueError(f'{e}') from None

  def remove_phone(self, phone):
    found_phone = self.find_phone(phone)
    if found_phone:
      self.phones.remove(found_phone)
      return True

    return False


  def edit_phone(self, old_phone, new_phone):
    phone_to_edit = self.find_phone(old_phone)
    if not phone_to_edit:
      raise ValueError("contact_not_found")

    try:
      validated_new_phone = Phone(new_phone)
      phone_to_edit.value = validated_new_phone.value
      return True

    except ValueError as e:
      raise ValueError(f'{e}') from None
      

  def find_phone(self, phone):
    for p in self.phones:
      if p.value == phone:
        return p

    return None
  
  def add_birthday(self, birthday_str):
    self.birthday = Birthday(birthday_str)

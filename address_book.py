from collections import UserDict
from utils import get_upcoming_birthdays

class AddressBook(UserDict):

  def add_record(self, record):
    if record.name.value in self.data:
      return False

    else:
      self.data[record.name.value] = record
      return True

  def find(self, name):
    record = self.data.get(name)
    return record

  def delete(self, name):
    if self.data.pop(name, None):
      return True

    return False
  
  def get_upcoming_birthdays(self):
    contacts = []
    for contact in self.data.values():
      if not (contact.birthday and contact.birthday.value):
        continue

      contacts.append({
        'name': contact.name.value,
        'phones': [p.value for p in contact.phones],
        'birthday': contact.birthday.value.strftime("%Y.%m.%d")
      })
    return get_upcoming_birthdays(contacts)

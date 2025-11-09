import pickle
from address_book import AddressBook
from record import Record
from utils import parse_input
from handlers import add_contact, birthdays, change_contact, show_phone, show_all, add_birthday, show_birthday, delete_contact, delete_phone_from_contact

BACKUP_FILE = "addressbook.pkl"

def save_data(book, filename=BACKUP_FILE):
  with open(filename, "wb") as f:
    pickle.dump(book, f)

def load_data(filename=BACKUP_FILE):
  try:
    with open(filename, "rb") as f:
      return pickle.load(f)
  except FileNotFoundError:
      return AddressBook()

def main():
    book = load_data()
    print("Welcome to the assistant bot!")
    try:
      while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
          save_data(book)
          print("Good bye!")
          break

        elif command == "hello":
          print("How can I help you?")

        elif command == "add":
          print(add_contact(args, book))

        elif command == "delete-contact":
          print(delete_contact(args, book))

        elif command == "change":
          print(change_contact(args, book))

        elif command == "delete-phone":
          print(delete_phone_from_contact(args, book))

        elif command == "phone":
          print(show_phone(args, book))

        elif command == "all":
          print(show_all(book))

        elif command == "add-birthday":
          print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(book))

        else:
            print("Invalid command.")
    except KeyboardInterrupt:
      save_data(book)
      print("\nGood bye!")

if __name__ == "__main__":
  main()
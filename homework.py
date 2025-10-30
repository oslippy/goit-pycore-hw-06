import re
from collections import UserDict
from exceptions import (
    InvalidNameError,
    InvalidPhoneError,
    PhoneNotFoundError,
    RecordNotFoundError,
)


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        if not value or not value.strip():
            raise InvalidNameError("Name cannot be empty.")
        super().__init__(value.strip())


class Phone(Field):
    def __init__(self, value):
        clean_number = re.sub(r"[^\d]", "", str(value))
        if not clean_number or len(clean_number) != 10:
            raise InvalidPhoneError("Phone number must contain exactly 10 digits.")
        super().__init__(clean_number)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str) -> None:
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone: str) -> None:
        phone_to_remove = Phone(phone)
        for x in self.phones:
            if x.value == phone_to_remove.value:
                self.phones.remove(x)
                return
        raise PhoneNotFoundError(f"Phone {phone} not found in record.")

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        old_phone_obj = Phone(old_phone)
        new_phone_obj = Phone(new_phone)

        for idx, x in enumerate(self.phones):
            if x.value == old_phone_obj.value:
                self.phones[idx] = new_phone_obj
                return
        raise PhoneNotFoundError(f"Phone {old_phone} not found in record.")

    def find_phone(self, phone: str) -> Phone:
        phone_to_find = Phone(phone)
        for p in self.phones:
            if p.value == phone_to_find.value:
                return p
        raise PhoneNotFoundError(f"Phone {phone} not found in record.")

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Record:
        return self.data.get(name)

    def delete(self, name: str) -> None:
        if name in self.data:
            del self.data[name]
        else:
            raise RecordNotFoundError(f"Record with name '{name}' not found.")


if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    for name, record in book.data.items():
        print(record)

    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)

    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")

    book.delete("Jane")

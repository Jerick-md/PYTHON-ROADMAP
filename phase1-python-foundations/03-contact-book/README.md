# ☎️ Contact Book

A beginner-friendly command-line contact book built with Python. It uses a dictionary to store contact names and phone numbers while the program is running.

## ✨ Features

- Add a contact with a name and phone number
- Prevent duplicate contact names
- Edit an existing contact's phone number
- Delete a contact
- Search for a contact by name
- View all contacts and the total contact count
- Exit the program

## 🛠️ Technologies

- Python 3
- No external libraries required


## 📋 Main Menu

```text
1. Add Contact
2. Edit Contact
3. Delete Contact
4. Search Contact
5. View All Contacts
6. Exit
```

Enter the number of your choice and follow the prompts.

## 🗂️ Data Structure

The program stores contacts in a dictionary, where the name is the key and the phone number is the value.

```python
ContactBook = {
    "Juan": "09123456789",
    "Maria": "09987654321"
}
```

Phone numbers are stored as strings to preserve leading zeros.

## 📚 Python Concepts Used

- Dictionaries
- Variables and user input
- `if`, `elif`, and `else` statements
- `while` and `for` loops
- Dictionary membership with `in`
- `.pop()` and `.items()`
- `len()` and `break`

## ⚠️ Limitations

Contacts are stored in memory only. They are lost when the program exits. Contact names are case-sensitive.

## 🔮 Future Improvements

- Save contacts to a JSON file
- Validate phone number format
- Add confirmation before deleting a contact
- Make contact search case-insensitive

## 👨‍💻 Developer
**Jerick T. Comedia**

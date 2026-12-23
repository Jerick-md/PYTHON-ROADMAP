print('☎️ === CONTACT BOOK === 📞')

# Store contact information
ContactBook = {}

while True:
    print('\n📒 === MAIN MENU ===')
    print('1. Add Contact')
    print('2. Edit Contact')
    print('3. Delete Contact')
    print('4. Search Contact')
    print('5. View All Contacts')
    print('6. Exit')

    AskUser = input('🤖 Enter your choice: ')

    # ADD CONTACT
    if AskUser == '1':
        Name = input('Enter your name: ')

        if Name in ContactBook:
            print('❌ Contact already exists!')
        else:
            Phone = input('Enter your phone number: ')
            ContactBook[Name] = Phone
            print('🎉 ADDED SUCCESSFULLY ✅')

    # EDIT CONTACT
    elif AskUser == '2':
        if not ContactBook:
            print('📭 No contacts available.')
        else:
            print(ContactBook)
            IsUpdate = input('Enter name to edit: ')

            if IsUpdate in ContactBook:
                NewPhone = input('Enter new phone number: ')
                ContactBook[IsUpdate] = NewPhone
                print('✏️ UPDATED SUCCESSFULLY ✅')
            else:
                print('❌ Contact not found!')

    # DELETE CONTACT
    elif AskUser == '3':
        IsDelete = input('Enter name to delete: ')

        if IsDelete in ContactBook:
            ContactBook.pop(IsDelete)
            print('🗑️ DELETED SUCCESSFULLY ✅')
        else:
            print('❌ Contact not found!')

    # SEARCH CONTACT
    elif AskUser == '4':
        IsSearch = input('Enter name to search: ')

        if IsSearch in ContactBook:
            print('🔍 CONTACT FOUND')
            print(f'👤 Name: {IsSearch}')
            print(f'📞 Phone: {ContactBook[IsSearch]}')
        else:
            print('❌ Contact not found!')

    # VIEW ALL CONTACTS
    elif AskUser == '5':
        if not ContactBook:
            print('📭 No contacts available.')
        else:
            print('\n📒 === CONTACT LIST ===')

            for Name, Phone in ContactBook.items():
                print(f'👤 Name: {Name}')
                print(f'📞 Phone: {Phone}')
                print('-----------------------')

            print(f'Total Contacts: {len(ContactBook)}')

    # EXIT PROGRAM
    elif AskUser == '6':
        print('☺️ COMEBACK AGAIN 📞')
        break

    # INVALID CHOICE
    else:
        print('❌ Invalid choice! Try again.')
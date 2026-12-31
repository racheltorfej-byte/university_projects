try:
    file = open("contacts.txt", "w")

    file.write("John - 09123456789\n")
    file.write("Sarah - 09123456780\n")
    file.write("David - 09123456781\n")

    file.close()

    file = open("contacts.txt", "r")

    contacts = file.readlines()

    print("Contacts:")
    for contact in contacts:
        print(contact.strip())

    print("Number of contacts:", len(contacts))

    file.close()

except OSError:
    print("An error occurred while working with the file.")

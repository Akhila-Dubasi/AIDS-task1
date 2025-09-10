books = {}  # Dictionary to store books

while True:
    print("Library Menu \n1. Add Book \n2. Remove Book \n3. Search Book \n4. Update Book Title \n5. Display All Books \n6. Exit")
    c = input("Enter choice (1-6): ")
    if c == "1":
        id = input("Enter Book ID: ")
        if id in books:
            print("Book ID already exists!")
        else:
            name = input("Enter Book Title: ")
            books[id] = name
            print(f"Book '{name}' added successfully.")
    elif c == "2":
        id = input("Enter Book ID to remove: ")
        if id in books:
            removed = books.pop(id)
            print(f"Book '{removed}' removed successfully.")
        else:
            print("Book ID not found.")
    elif c == "3":
        id = input("Enter Book ID to search: ")
        if id in books:
            print(f"Book ID: {id}, Title: {books[id]}")
        else:
            print("Book not found.")
    elif c == "4":
        id = input("Enter Book ID to update: ")
        if id in books:
            name = input("Enter new title: ")
            books[id] = name
            print(f"Book ID {id} updated to '{name}'.")
        else:
            print("Book ID not found.")
    elif c == "5":
        if books:
            print("All Books in Library:")
            for id, name in books.items():
                print(f"Book ID: {id}, Title: {name}")
        else:
            print("No books in library.")
    elif c == "6":
        break

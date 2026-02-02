# Dictionaries to store books
library = {}
issued_books = {}


# Function to add books
def add_book():
    book_id = input("Enter book ID: ")
    book_name = input("Enter book name: ")
    library[book_id] = book_name
    print("Book added successfully!")


# Function to issue books
def issue_book():
    book_id = input("Enter book ID to issue: ")

    if book_id in library:
        issued_books[book_id] = library[book_id]
        del library[book_id]
        print("Book issued successfully!")
    else:
        print("Book not available!")


# Function to return books
def return_book():
    book_id = input("Enter book ID to return: ")

    if book_id in issued_books:
        library[book_id] = issued_books[book_id]
        del issued_books[book_id]
        print("Book returned successfully!")
    else:
        print("Invalid book ID!")


# Function to search books
def search_book():
    book_id = input("Enter book ID to search: ")

    if book_id in library:
        print("Book Available:", library[book_id])
    elif book_id in issued_books:
        print("Book is currently issued:", issued_books[book_id])
    else:
        print("Book not found!")


# Main Program
def main():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Search Book")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            issue_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            search_book()
        elif choice == "5":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")


# Run Program
main()

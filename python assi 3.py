# name : ravi , rollno: 2501010129
class Book:
    def init(self, title, author, isbn, status="Available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status
    def display(self):
        print(f"{self.title} | {self.author} | {self.isbn} | {self.status}")
    def issue(self):
        if self.status == "Issued":
            print("Book already issued.")
        else:
            self.status = "Issued"
            print("Book issued successfully.")
    def return_book(self):
        if self.status == "Available":
            print("Book is already available.")
        else:
            self.status = "Available"
            print("Book returned successfully.")
    def save(self):
        try:
            with open("library.txt", "a") as f:
                f.write(f"{self.title},{self.author},{self.isbn},{self.status}\n")
            print("Book saved to file.")
        except:
            print("Error while saving data.")
            
def load_books():
    books = []
    try:
        with open("library.txt", "r") as f:
            for line in f:
                title, author, isbn, status = line.split(",")
                books.append(Book(title, author, isbn, status))
    except FileNotFoundError:
        pass  # File doesn't exist yet
    return books
# ------------------- MAIN PROGRAM -------------------
books = load_books()
while True:
    print("\n1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number!")
        continue
    if choice == 1:
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        b = Book(title, author, isbn)
        b.save()
        books.append(b)
    elif choice == 2:
        if not books:
            print("No books found.")
        else:
            for b in books:
                b.display()
    elif choice == 3:
        isbn = input("ISBN to issue: ")
        for b in books:
            if b.isbn == isbn:
                b.issue()
                break
        else:
            print("Book not found.")
    elif choice == 4:
        isbn = input("ISBN to return: ")
        for b in books:
            if b.isbn == isbn:
                b.return_book()
                break
        else:
            print("Book not found.")
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
import logging
from library_manager.inventory import LibraryInventory
from library_manager.book import Book
# --- TASK 5: LOGGING CONFIGURATION ---
# This block MUST start at the far left margin (no indentation)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("library.log"), # Writes to file
        logging.StreamHandler()            # Prints to console
    ] # <--- Note the bracket and parenthesis end here
)
def menu():
    print("\n===== LIBRARY INVENTORY MANAGER =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View All Books")
    print("5. Search Book")
    print("6. Exit")
def main():
    inventory = LibraryInventory()
    while True:
        menu()
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                title = input("Title: ")
                author = input("Author: ")
                isbn = input("ISBN: ")
                inventory.add_book(Book(title, author, isbn))
                print("Book added successfully.")
            elif choice == "2":
                isbn = input("Enter ISBN to issue: ")
                book = inventory.search_by_isbn(isbn)
                if book and book.issue():
                    inventory.save_books()
                    print("Book issued.")
                else:
                    print("Book unavailable or not found.")
            elif choice == "3":
                isbn = input("Enter ISBN to return: ")
                book = inventory.search_by_isbn(isbn)
                if book:
                    book.return_book()
                    inventory.save_books()
                    print("Book returned.")
                else:
                    print("Book not found.")
            elif choice == "4":
                books = inventory.display_all()
                for b in books:
                    print(b)
            elif choice == "5":
                keyword = input("Enter title to search: ")
                results = inventory.search_by_title(keyword)
                if results:
                    for b in results:
                        print(b)
                else:
                    print("No book found.")
            elif choice == "6":
                print("Exiting program...")
                break
            else:
                print("Invalid option.")
        except Exception as e:
            print("Error:", e)
if __name__ == "_main_":
    main()
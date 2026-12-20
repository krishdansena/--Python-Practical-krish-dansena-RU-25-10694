
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 3
# Question: Q3.3
# Program: OOP Library Management System

from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0


class Library:
    default_loan_days = 14
    fine_per_day = 5

    def __init__(self):
        self.books = {}
        self.members = {}
        self.logs = []

    @classmethod
    def set_loan_days(cls, days):
        cls.default_loan_days = days

    def add_book(self, book):
        if book.isbn in self.books:
            print("Book already exists!")
            return

        self.books[book.isbn] = book
        print("Book added successfully!")

    def add_member(self, member):
        self.members[member.member_id] = member
        print("Member registered successfully!")

    def search_book(self, keyword):
        found = False

        for book in self.books.values():
            if (keyword.lower() in book.title.lower() or
                    keyword.lower() in book.author.lower()):
                print(book.title, "-", book.author,
                      "- Available:", book.available)
                found = True

        if not found:
            print("No book found!")

    def issue_book(self, isbn, member_id):
        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book:
            print("Book not found!")
            return

        if not member:
            print("Member not found!")
            return

        if not book.available:
            print("Book is not available!")
            return

        if len(member.borrowed_books) >= 3:
            print("Borrowing limit reached!")
            return

        due_date = date.today() + timedelta(
            days=Library.default_loan_days
        )

        book.available = False
        member.borrowed_books.append((isbn, due_date))

        self.logs.append(
            f"{member.name} borrowed {book.title} on {date.today()}"
        )

        print("Book issued successfully!")
        print("Due Date:", due_date)

    def return_book(self, isbn, member_id):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if not member or not book:
            print("Invalid member or book!")
            return

        borrowed = None

        for item in member.borrowed_books:
            if item[0] == isbn:
                borrowed = item
                break

        if borrowed is None:
            print("This member has not borrowed this book!")
            return

        due_date = borrowed[1]
        days_late = max(0, (date.today() - due_date).days)
        fine = days_late * self.fine_per_day

        member.fine_balance += fine
        member.borrowed_books.remove(borrowed)
        book.available = True

        self.logs.append(
            f"{member.name} returned {book.title} on {date.today()}"
        )

        print("Book returned successfully!")
        print("Late Fine:", fine)
        print("Total Fine Balance:", member.fine_balance)

    def show_logs(self):
        print("\n===== TRANSACTION LOG =====")

        if not self.logs:
            print("No transactions found.")

        for log in self.logs:
            print(log)


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Show Transaction Logs")
    print("7. Change Loan Days")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        isbn = input("Enter ISBN: ")

        if not Book.validate_isbn(isbn):
            print("Invalid ISBN! Enter 10 or 13 digits.")
            continue

        title = input("Enter Book Title: ")
        author = input("Enter Author: ")

        library.add_book(Book(isbn, title, author))

    elif choice == "2":
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")

        library.add_member(Member(member_id, name))

    elif choice == "3":
        keyword = input("Enter title or author: ")
        library.search_book(keyword)

    elif choice == "4":
        isbn = input("Enter ISBN: ")
        member_id = input("Enter Member ID: ")

        library.issue_book(isbn, member_id)

    elif choice == "5":
        isbn = input("Enter ISBN: ")
        member_id = input("Enter Member ID: ")

        library.return_book(isbn, member_id)

    elif choice == "6":
        library.show_logs()

    elif choice == "7":
        try:
            days = int(input("Enter new loan days: "))

            if days <= 0:
                print("Loan days must be positive!")
            else:
                Library.set_loan_days(days)
                print("Loan period updated!")

        except ValueError:
            print("Enter a valid number!")

    elif choice == "8":
        print("Library System Closed!")
        break

    else:
        print("Invalid choice! Try again.")

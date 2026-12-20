# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 3
# Question Number: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0: cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, query):
        return [b for b in self.catalog.values()
                if query.lower() in b.title.lower() or query.lower() in b.author.lower()]

    def issue(self, member_id, isbn):
        member, book = self.members[member_id], self.catalog[isbn]
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit reached.")
        due = date.today().toordinal() + self.default_loan_days
        member.borrowed[isbn] = due
        book.available = False
        self.log.append(f"Issued {isbn} to {member_id}")
        print("Issued. Due date ordinal:", due)

    def return_book(self, member_id, isbn, days_late=0):
        member, book = self.members[member_id], self.catalog[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed the book.")
        fine = max(0, days_late) * 5
        member.fine_balance += fine
        del member.borrowed[isbn]
        book.available = True
        self.log.append(f"Returned {isbn} by {member_id}; fine Rs.{fine}")
        print("Returned. Fine: Rs.", fine)

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Author"))
library.add_book(Book("1234567890123", "Data Science Intro", "B. Writer"))
library.add_member(Member("M01", "Niraj"))
while True:
    print("\n1.Search 2.Issue 3.Return 4.Add member 5.Set loan days 6.Log 0.Exit")
    choice = input("Choice: ")
    try:
        if choice == "0": break
        elif choice == "1":
            for book in library.search(input("Title/author keyword: ")):
                print(book.isbn, book.title, book.author, "Available:", book.available)
        elif choice == "2": library.issue(input("Member ID: "), input("ISBN: "))
        elif choice == "3": library.return_book(input("Member ID: "), input("ISBN: "), int(input("Days late: ")))
        elif choice == "4": library.add_member(Member(input("ID: "), input("Name: ")))
        elif choice == "5": Library.set_loan_days(int(input("Loan days: ")))
        elif choice == "6": print(*library.log, sep="\n")
        else: print("Invalid choice.")
    except (KeyError, ValueError) as error:
        print("Operation failed:", error)

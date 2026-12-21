class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book_id, title, author):
        book = {
            "Book ID": book_id,
            "Title": title,
            "Author": author,
            "Available": True,
        }
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        print(" Library Books ")
        for book in self.books:
            print("Book ID:", book["Book ID"])
            print("Title:", book["Title"])
            print("Author:", book["Author"])
            if book["Available"]:
                print("Status: Available")
            else:
                print("Status: Borrowed")

    def borrow_book(self, book_id):
        for book in self.books:
            if book["Book ID"] == book_id:
                if book["Available"]:
                    book["Available"] = False
                    print("Book borrowed successfully!")
                else:
                    print("Book is already borrowed!")
                return
        print("Book not found!")

    def return_book(self, book_id):
        for book in self.books:
            if book["Book ID"] == book_id:
                if not book["Available"]:
                    book["Available"] = True
                    print("Book returned successfully!")
                else:
                    print("Book was not borrowed!")
                return
        print("Book not found!")


library = Library()
library.add_book(1, "Python Basics", "Rahim")
library.add_book(2, "Basic of SQL", "Karim")
library.add_book(3, "Core Programming", "Ayesha")
library.add_book(4, "Data Science", "Sadia")
library.add_book(5, "Web Development", "Sarah")
library.display_books()
library.borrow_book(1)
library.borrow_book(1)
library.return_book(1)
library.return_book(1)
library.display_books()



class Employee:
    def __init__(self, employee_id, name, basic_salary, allowance, deduction):
        self.employee_id = employee_id
        self.name = name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction

    def calculate_gross_salary(self):
        return self.basic_salary + self.allowance

    def calculate_net_salary(self):
        return self.calculate_gross_salary() - self.deduction

    def display_details(self):
        print("    Employee Details    ")
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.name)
        print("Basic Salary: Tk.", self.basic_salary)
        print("Allowance: Tk.", self.allowance)
        print("Deduction: Tk.", self.deduction)
        print("Gross Salary: Tk.", self.calculate_gross_salary())
        print("Net Salary: Tk.", self.calculate_net_salary())

emp1 = Employee(101, "Sadia", 20000, 5000, 2000)
emp2 = Employee(102, "Rahim", 25000, 6000, 3000)
emp3 = Employee(103, "Karim", 22000, 4000, 1000)
employees = [emp1, emp2, emp3]

for emp in employees:
    emp.display_details()

highest = employees[0]

for emp in employees:
    if emp.calculate_net_salary() > highest.calculate_net_salary():
        highest = emp

print("     Highest Paid Employee    ")
print("Employee Name:", highest.name)
print("Net Salary: Tk.", highest.calculate_net_salary())



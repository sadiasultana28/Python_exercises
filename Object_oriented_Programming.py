class Student:
    def __init__(self, student_name, student_id, department, cgpa):
        self.name = student_name
        self.id = student_id
        self.dept = department
        self.cgpa = cgpa
    def display(self):
        print("Student Name: ", self.name)
        print ("Student ID: " , self.id)
        print("Department: " , self.dept)
        print("cgpa: ", self.cgpa)
student1= Student("Rahim", 556071,"CSE", 3.55)
student1.display()
student2= Student("Karim", 556072, "CSE" , 3.67)
student2.display()
student3= Student("Ayesha", 556073, "CSE", 3.88)
student3.display()


class BankAccount:
    def __init__(self,account_holder, account_number, balance):
       self.name = account_holder
       self.number = account_number
       self.balance = balance
    def deposite(self,amount):
        self.balance += amount
        print("Successfully deposited")
    def withdraw(self,amount):
        self.balance -= amount
        if amount > self.balance:
            print("Transaction Failed")
        else: 
            print("Successfully withdrawn")
    def check_balance(self):
        print("Final Balance: ", self.balance)
        return self.balance
account1 = BankAccount ("Ayesha" , 567890, 10000)
name = account1.name
print("Account Holder: ", name)
account1.deposite(550)
account1.withdraw(600)
account1.check_balance()


class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def calculate_area(self):
        return self.length * self.width
    def calculate_perimeter(self):
        return 2 * (self.length + self.width)
    def display_details(self):
        print("Length: ", self.length)
        print("Width: " , self.width)
        print("Area: ", self.calculate_area())
        print("Perimeter: ", self.calculate_perimeter())
rectangle1 = Rectangle(12,8)
rectangle2 = Rectangle(11,9.5)
rectangle3 = Rectangle(8,8)
rectangle1.display_details()
rectangle2.display_details()
rectangle3.display_details()


class Employee:
    def __init__(self,employee_name,employee_id,salary,designation):
        self.name = employee_name
        self.id = employee_id
        self.salary = salary 
        self.designation = designation
    def details(self):
        print("Employee Name: ", self.name)
        print("Employee_id: ", self.id)
        print("Employee Salary", self.salary)
        print("Designation", self.designation)
    def annual_salary(self):
        return self.salary * 12 
    def increment_amount(self,percentage):
        inc = self.salary * (percentage/100)
        self.salary += inc
        return inc
employee1= Employee("Rahim", 567890, 40000, "pharmacist")
employee1.details()
print("Annual Salary: ", employee1.annual_salary())
inc = employee1.increment_amount(10)
print("Increment: ", inc)


class Wallet: 
    def __init__(self,balance):
        self.__balance = balance
    def add_money(self,amount):
        self.__balance += amount
        return self.__balance
    def spend_money(self,amount):
        self.__balance -= amount
        if amount > self.__balance:
            print("Unsucessfull")
        else: 
            print("Successfull")
    def current_balance(self):
        return self.__balance
Wallet1= Wallet(5000)
Wallet1.add_money(500)
Wallet1.spend_money(800)
print("current balance", Wallet1.current_balance())


class Vehicle: 
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model 
        self.year = year 
    def display_info(self):
        print("Brand Name: ",self.brand)
        print("Model No: ", self.model)
        print("Year: ", self.year)
    def start_engine(self):
        print ("Engine starting in 1 2 3...")
class Car(Vehicle):
    def __init__(self,brand,model,year,fuel_type):
        super().__init__(brand,model,year)
        self.fuel_type = fuel_type
    def display_info(self):
        print("__Car Information__")
        super().display_info()
        print("Fuel type: ", self.fuel_type)
car1=Car("Toyota", "T-206767", 2013,"Gas")
car1.display_info()
car1.start_engine()
class Bike(Vehicle):
    def __init__(self,brand,model,year,color):
        super().__init__(brand,model,year)
        self.color = color
    def display_info(self):
        print("__Bike Information__")
        super().display_info()
        print("color: ", self.color)
bike1=Bike("Suzuki", "Gixxer FI ABS", 2026, "Black-gray")
bike1.display_info()
bike1.start_engine()
class Truck(Vehicle):
    def __init__(self,brand,model,year,capacity):
        super().__init__(brand,model,year)
        self.capacity = capacity
    def display_info(self):
        print("__Truck Information__")
        super().display_info()
        print("capacity: ", self.capacity)
Truck1=Truck("Rastar boss", "10000", 2012, "500 ton")
Truck1.display_info()
Truck1.start_engine()


class Person:
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address = address
    def display(self):
        print("User name: ", self.name)
        print("User age: ", self.age)
        print("Address: ", self.address)
class Student(Person):
    def __init__(self,name,age,address,student_id,department):
        super().__init__(name,age,address)
        self.student_id = student_id
        self.department = department
    def display(self):
        print("__Information of Student__")
        super().display()
        print("Student_id: " ,self.student_id)
        print("Department: ", self.department)
stu1=Student("Ayesha", 27 , "Mirpur" , 20203061, "Pharmacy")
class Teacher(Person):
    def __init__(self,name,age,address,employee_id,subject,salary):
        super().__init__(name,age,address)
        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary
    def display(self):
        print("__Information of Teacher__")
        super().display()
        print("Employee_id: " ,self.employee_id)
        print("Subject: ", self.subject)
        print("Salary: ", self.salary)
Tea1=Teacher("Saad", 28 , "Malibagh" , "EMP-3078", "Data Science", 45000)
stu1.display()
Tea1.display()


class Book: 
    def __init__(self,title,author,ISBN,availability=True):
        self.title = title
        self.author = author
        self.isbn = ISBN
        self.availability = availability
    def borrow_book(self):
        if self.availability == True:
            print("Great!! You have borrowed", self.title)
        else: 
            print("Unavailable")
    def return_book(self):
        if self.availability == False:
            print("Successfully returned")
        else:
            print("Return Failed")
    def display_book_info(self):
        status = "Available" if self.availability else "Borrowed"
        print("Title: " ,self.title)
        print("Author: ",self.author)
        print("ISBN: ", self.isbn)
        print("Availability:" ,status)
book1= Book("Himu", "Humayun Ahmed" , 67890,)
book1.borrow_book()
book1.return_book()
book1.display_book_info()
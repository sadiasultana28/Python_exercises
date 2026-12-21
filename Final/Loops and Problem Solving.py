balance = 20000
for i in range(1000):

    print("     ATM MENU    ")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        print("Current Balance: Tk.", balance)

    elif choice == "2":
         amount = int(input("Enter deposit amount: "))
         if amount > 0:
                balance += amount
                print("Deposit successful!")
                print("New Balance: Tk.", balance)
         else:
                print("Amount must be positive.")

    elif choice == "3":
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Amount must be positive.")
            elif amount > balance:
                print("Insufficient balance!")
            else:
                balance -= amount
                print("Withdrawal successful!")
                print("Remaining Balance: Tk.", balance)

    elif choice == "4":
        print("Thank you for using our ATM!")
        break 

    else:
        print("Invalid choice! Please try again.")
        break


name = input("Enter employee name: ")
present = 0
absent = 0

for day in range(1, 8):
    status = input("Enter attendance for day " + str(day) + " (P/A): ")
    status = status.upper()

    if status == "P":
        present += 1
    elif status == "A":
        absent += 1
    else:
        print("Invalid input! Enter P or A.")
        break
percentage = (present / 7) * 100

print("     Attendance Report    ")
print("Employee Name:", name)
print("Present Days:", present)
print("Absent Days:", absent)
print("Attendance Percentage:", percentage, "%")

if percentage >= 90:
        print("Eligible for attendance bonus.")
else:
        print("Not eligible for attendance bonus.")

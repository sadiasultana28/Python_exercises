age = int(input("Enter age: "))

if age < 0:
  print("Invalid age: Age cannot be negative.")
elif age < 5:
  print("Ticket price: Free")
elif age <= 12:
  print("Ticket price: Tk 100")
elif age <= 59:
  print("Ticket price: Tk 200")
else:
  print("Ticket price: Tk 100")
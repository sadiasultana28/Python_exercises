menu = {
    "Burger": 250,
    "Pizza": 500,
    "Pasta": 300,
    "Coffee": 120,
    "Sandwich": 180
}
def display_menu():
    print("   Restaurant Menu   ")

    for item, price in menu.items():
        print(item, "- Tk.", price)
def calculate_bill(order):
    subtotal = 0
    print("    Itemized Bill    ")
    for item, quantity in order.items():
        price = menu[item]
        total = price * quantity
        subtotal += total
        print(item, "x", quantity, "=", total)
    if subtotal > 1000:
        discount = subtotal * 0.10
    else:
        discount = 0

    discounted_total = subtotal - discount
    vat = discounted_total * 0.05
    final_bill = discounted_total + vat
    
    print("Subtotal: Tk.", subtotal)
    print("Discount: Tk.", discount)
    print("VAT (5%): Tk.", vat)
    print("Final Bill: Tk.", final_bill)

order = {}

while True:
    display_menu()
    item = input("Enter item name or 'done': ").title()
    if item == "Done":
        break
    if item not in menu:
        print("Item not available!")
        continue
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Invalid quantity!")
        continue
    if item in order:
        order[item] += quantity
    else:
        order[item] = quantity
if order:
    calculate_bill(order)
else:
    print("No items ordered.")

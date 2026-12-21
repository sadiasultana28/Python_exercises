customer_name = input("Enter the customer name: ")
units = float(input("Enter the consumed units: "))
if units < 0: 
    print("Invalid Units")
else:
    if units <= 100:
        bill = units*5
    elif units > 100 and units <= 200:
        bill = units*7
    elif units > 200 and units <=300:
        bill = units*8
    else:
        bill = units*10
total_bill = bill + 100
print("   Electricity Bill   ")
print("Customer Name: ", customer_name)
print("Units Consumed: ", units)
print("Total Bill:  Tk.", total_bill)


amount = float(input("Enter purchase amount: "))
if amount < 0:
    print("Invalid Purchase Amount")
else: 
    if amount < 1000:
        discount = 0
    elif amount < 5000:
        discount = amount * 0.05
    elif amount < 10000:
        discount = amount * 0.10
    else:
        discount = amount * 0.15
after_discount = amount - discount 
if after_discount < 3000:
    delivery_charge = 100
else:
    delivery_charge = 0
final_amount = after_discount + delivery_charge
print ("    Shopping Bill     ")
print("Purchase amount: ", amount)
print("Discount amount: " ,discount)
print("Delivery Charge: ", delivery_charge)
print("Total amount:  Tk", final_amount)

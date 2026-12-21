dictionary = {
    "Name": "Rahim",
    "Age" : 26,
    "Department" : "CSE",
    "CGPA" : "3.75"
}
print(dictionary)


student = {"name": "Rahim", "age": 21, "department": "CSE"}
student["cgpa"] = "3.75"
print(student)
student.update({"age": 22})
print(student)
student.update({"department": "AI"})
print(student)
student.pop("cgpa")
print(student)


student = {"name": "Karim", "age": 23, "department": "EEE"}
keys = student.keys()
print(keys)
values = student.values()
print(values)
items = student.items()
print(items)
get = student.get("CGPA")
print(get)


product_price = {
    "Mobile" : "50000",
    "Laptop" : "65000",
    "Tv" : "32000",
    "Ac" : "84000",
    "Washing Machine" : "70000"
}
print(product_price)
if "Laptop" in product_price:
    print("The price of laptop is 65000")
else :
    print("Product not found")


dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}
merged = dict1|dict2
print(merged)
merged["e"] = 50
print(merged)


students = {
 "student1": {"name": "Rahim", "marks": 85},
 "student2": {"name": "Karim", "marks": 90},
 "student3": {"name": "Sakib", "marks": 78}
}
print(students["student1"])
print(students["student2"])
print(students["student3"])


keys = ["name", "age", "department"]
values = ["Rahim", 22, "CSE"]
dictionary = dict(zip(keys,values))
print(dictionary)


products = {
    "Laptop": 50000,
    "Mobile": 20000,
    "Headphones": 3000
}

products["Laptop"] = products["Laptop"] * 1.10
products["Mobile"] = products["Mobile"] * 1.10
products["Headphones"] = products["Headphones"] * 1.10
print("Updated Product Prices:", products)


set= {10, 20, 30, 20, 40, 10, 50}
print(set)
print(len(set))


numbers = {10, 20, 30, 40, 50}
numbers.add(60)
numbers.update(["70"])
numbers.remove(30)
numbers.discard(100)
print(numbers)


A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(B.difference(A))

names = ["Rahim", "Karim", "Rahim", "Sakib", "Karim", "Nila"]
set1= set(names)
print(set1)
list1= list(set1)
print(list1)
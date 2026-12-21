def greet():
    print("Welcome to python programming")
greet()

def greet_user(name):
    print("Hello", name,"!!" "Have a nice day")
greet_user("John")

def add(a,b):
    return a+b
print(add(10,30))

def square(number):
    return number**2
print(square(10))

def check_even_odd(number):
    if number %2 == 0:
        print("Even")
    else:
        print("odd")
check_even_odd(5)

def find_max(a, b, c):
    if a > b and a > c :
        return a
    elif b > a and b > c:
        return b
    else:
        return c
print(find_max(10,15,20))

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius* 9/5) + 32
    return fahrenheit
print(celsius_to_fahrenheit(26))

def calculate_area(length, width):
    return length*width
print(calculate_area(5,7))

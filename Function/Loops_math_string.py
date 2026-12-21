def factorial(n):
    result = 1
    for i in range(1, n+1):
        result = result * i
    return result
print(factorial(5))

def multiplication_table(number):
    for i in range(1, 11):
        print(number, "x", i, "=", number * i)
multiplication_table(5)

def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True
print(is_prime(5))

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
print(count_vowels("Data Structure"))

def sum_of_digits(number):
    total = 0
    for digit in str(abs(number)):
        total += int(digit)
    return total 
print(sum_of_digits(2027))

def is_palindrome(text):
    if text == text[::-1]:
        return True
    else: 
        return False
print(is_palindrome("madam"))

def print_even_numbers(start,end):
    for num in range(start, end + 1):
        if num % 2 == 0:
         print(num)
print_even_numbers(1,10)
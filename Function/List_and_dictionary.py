def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total 
print(calculate_sum([10,20,15,30,25]))

def find_largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest
print(find_largest([10,50,65,80,20]))

def remove_duplicates(items):
    unique = []
    for item in items:
        if item not in unique:
            unique.append(item)
    return unique
print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

def calculate_average(marks):
    total = 0
    for mark in marks:
        total += mark
    return total / len(marks)
print(calculate_average([80, 90, 70, 85]))

def count_words(sentence):
    words = sentence.split()
    result = {}
    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result
print(count_words("python is a part of Data Science"))
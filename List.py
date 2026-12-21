#1
Programming_languages = ["Java", "Python", "Sql" , "R" , "C"]
print(Programming_languages)
print(Programming_languages[0] , Programming_languages [4])
print(Programming_languages[1] , Programming_languages[3])
print(len(Programming_languages))

#2
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
print(numbers[0:4])
print(numbers[5:8])
print(numbers[2], numbers[5])
numbers.reverse()
print(numbers)

#3
fruits = ["Apple" , "Banana" ,"Lichi","Avocado" , "Watermelon"]
fruits.insert(1, "Mango")
fruits.append("Orange")
fruits.insert(1 , "Pineapple")
fruits.remove("Apple")
print(fruits)

#4
numbers = [15, 25, 35, 45, 55]
numbers.append(65)
num2 = [75, 85]
numbers.extend(num2)
numbers.pop
numbers.sort(reverse= True)
print(numbers)
total_sum= sum(numbers)
print(total_sum)

#5
numbers = [10, 20, 30, 20, 40, 20, 50]
numbers.count(20)
print(numbers.count(20))
numbers.index(40)
print(numbers.index(40))
if 60 in numbers:
    print("The number 60 in list")
else :
    print(" The number 60 is absent")
if 30 in numbers:
    print ("The number 30 in list")
else :
    print("The number 30 is absent")

#6
numbers = [45, 12, 78, 23, 56, 9]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)
numbers.copy()
print(numbers)
numbers.reverse()
print(numbers)

#7
list1 = [10, 20, 30]
list2 = [40, 50, 60]
Combine = list1+ list2
print(Combine)
list3 = list1*3
print (list3)
if 50 in Combine:
    print ("50 in present")
else :
    print(" 50 is absent")
print(Combine[1:5])


#8
numbers = [10, 20, 10, 30, 20, 40, 30, 50]
set(numbers = [10, 20, 10, 30, 20, 40, 30, 50])
print(set)

#9
students_marks = [78,90,56,67,89]
highest = max(students_marks)
print("The highest marks =", highest)
lowest= min(students_marks)
print("The lowest marks = " , lowest)
total = sum(students_marks)
print("The total marks = " , total)
avg_marks = total/5
print("The average marks = ", avg_marks)
if 100 in students_marks:
    print("100 is present")
else :
    print("100 is not present")

#10
data = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
print(data[0][1])
print(data[1][1])
print(data[2][2])
print(data[1])
newlist= data[0]
print(newlist)

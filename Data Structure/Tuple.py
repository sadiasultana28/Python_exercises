country = ("bangladesh","india","uSA","japan","korea")
print(country[0])
print(country[-1])
print(country[0:3])
print(len(country))


numbers = (10, 20, 30, 20, 40, 20, 50)
print(numbers.count(20))
print(numbers.index(40))
if 60 in numbers:
    print("Yes,60 exists")
else :
    print("no")
print(max(numbers))
print(min(numbers))


t1 = (1, 2, 3)
t2 = (4, 5, 6)
combined = t1+t2
print(combined)
print(t1*2)
print(combined[2:6])


student = ("Rahim", 22, "CSE", 3.75)
(Name, Age, Department , CGPA)= student
print(Name)
print(Age)
print(Department)
print(CGPA)


numbers = (10, 20, 30, 40, 50)
tuplist=list(numbers)
print(tuplist)
tuplist[2]= 35
print(tuplist)
reversenum= tuple(tuplist)
print(reversenum)


a = 10
b = 20
a,b = b,a
print("After Swapping: ")
print("a = ", a)
print("b = ", b)


data = (("Rahim", 80), ("Karim", 90), ("Sakib", 85))
print("Rahim's marks:", data[0][1])
print("Karim's marks:", data[1][1])
print("Sakib's name:", data[2][0])
print("Complete second inner tuple:", data[1])


List= [45,56,67,78,89]
tup=tuple(List)
print(tup)
print(type(tup))
list2 = list(tup)
print(list2)
print(type(list2))
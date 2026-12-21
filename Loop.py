#1
for n in range(1,21):
    print(n)

#2
for n in range(1,51):
    if n %2==0:
        print(n)

# #3
for n in range(1,31,2):
    print(n)

#4
num = int(input("Enter Your Number: "))
for n in range(1, 11):
    print(f"{num}*{n} ={num*n}")

#5
Sum = 0
for i in range(1,101):
   Sum += i
   print(Sum)
#6
for n in range(20,0,-1):
   print(n)

#7
for n in range(1,16):
    print(f"{n}= {n**2}")

#8
String=input("Enter the name: ")
for s in String:
    print(s) 

#9
sum = 0
for e in range(1,101):
    if e%2==0:
        sum +=e
        print("Total sum: " , sum)

#11
String = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = 0
for char in String:
    if char in vowels:
        vowel_count += 1
print(f"Number of vowels: {vowel_count}")

# #12
string = "Python"
rev_str = ""
for s in string:
    rev_str = s+rev_str
    print(rev_str)
# #13
numbers = [12, 45, 7, 89, 34, 67, 23]
large = numbers[0]
for num in numbers:
    if num > large:
        large= num
    print(large)
#14
numbers = [10, -5, 0, 25, -12, 8, 0, -3, 15]
positive= 0
negative = 0
zero = 0
for num in numbers:
    if num > 0:
        positive +=1
    elif num < 0:
        negative +=1
    else :
        zero +=1
print("The positive numbers: ", positive)
print("The negative numbers: ", negative)
print("Zeros: ", zero)
#15
numbers = [10, 20, 30, 40, 50]
sum = 0
avg = 0
for num in numbers:
    sum += num
    avg +=1
average = sum/avg
print(average)
#16
String = input("Enter the name: ")
count = 0
for c in Stringtring:
    if c==count:
        count+=1
print("The particular character", String)
#20
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
Common=[]
for n in list1:
    if n in list2:
        Common.append(n)
        print("Common Element", Common)
#21
n = int(input("Enter number of: "))
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
#22
rows = 5
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
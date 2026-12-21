a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
  if a == b == c:
    print("Valid triangle: Equilateral")
  elif a == b or b == c or a == c:
    print("Valid triangle: Isosceles")
  else:
    print("Valid triangle: Scalene")
else:
  print("Invalid triangle")
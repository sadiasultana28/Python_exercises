string = input("Enter a string: ")
char = input("Enter a character: ")
count = string.lower().count(char.lower())
print(f"'{char}' appears {count} time(s).")
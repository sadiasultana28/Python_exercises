word = input("Enter a word: ")
word2 = word.lower()
if word2 == word[::-1]:
    print("The word is a palindrome")
else:
    print("The word is not a palindrome")
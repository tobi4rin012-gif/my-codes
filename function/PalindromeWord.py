def palindrome(word):

    if word == word[::-1]:
        return True
    else:
        return False

word = input("Enter a word: ")

if palindrome(word):
    print(word, "is a palindrome.")
else:
    print(word, "is not a palindrome.")

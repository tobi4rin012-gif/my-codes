import string

text = "HELLO!!! I love Python Programming."

text = text.lower()
text = text.translate(str.maketrans("", "", string.punctuation))

tokens = text.split()

word_numbers = {}

for i, word in enumerate(set(tokens)):
    word_numbers[word] = i + 1

print("Original Text:", "HELLO!!! I love Python Programming.")
print("Processed Text:", text)
print("Tokens:", tokens)
print("Word Numbers:", word_numbers)
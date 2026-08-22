string = input("Enter a string: ")
old_word = input("Enter word to replace: ")
new_word = input("Enter special character: ")

result = string.replace(old_word, new_word)

print("Original String:", string)
print("After Replacement:", result)
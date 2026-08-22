import re

text = input("Enter the text: ")

pattern = r'\b\d{10}\b'

numbers = re.findall(pattern, text)

if numbers:
    print("Mobile Number(s) Found:")
    for num in numbers:
        print(num)
else:
    print("No mobile number found.")
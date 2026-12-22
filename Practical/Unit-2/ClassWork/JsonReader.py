import json

#Json Reader Example

with open("employees.json","r") as file:

    data=json.load(file)
for row in data:
    print(row)


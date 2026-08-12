import json

#Json Writer Example

employee=[{"name": "John", "age": 30, "city": "New York"},
          {"name": "Alice", "age": 25, "city": "Los Angeles"}]

with open("employees.json", "w") as file:
    json.dump(employee, file)

print("JSON file created successfully")
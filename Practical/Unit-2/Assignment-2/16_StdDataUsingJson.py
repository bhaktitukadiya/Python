import json

student = {
    "name": "Bhakti",
    "roll_no": 101,
    "course": "BCA",
    "semester": 5,
    "city": "Porbandar"
}

# Store student data in JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Student data stored successfully.")

# Retrieve student data from JSON file
with open("student.json", "r") as file:
    data = json.load(file)

# Print key and value
for key, value in data.items():
    print(key, ":", value)
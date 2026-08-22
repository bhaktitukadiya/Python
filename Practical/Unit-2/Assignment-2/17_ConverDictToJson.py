import json

student = {
    "name": "Bhakti",
    "roll_no": 101,
    "course": "BCA",
    "semester": 5
}

json_data = json.dumps(student, indent=4)

print("Dictionary:")
print(student)

print("\nJSON Format:")
print(json_data)
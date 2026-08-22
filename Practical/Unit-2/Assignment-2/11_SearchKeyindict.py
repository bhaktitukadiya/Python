student = {
    "Name": "Bhakti",
    "Roll No": 101,
    "Course": "BCA",
    "Semester": 5,
    "City": "Porbandar"
}

key = input("Enter key to search: ")

if key in student:
    print("Key found!")
    print("Value:", student[key])
else:
    print("Key not found!")
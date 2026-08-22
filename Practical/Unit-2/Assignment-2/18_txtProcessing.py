import csv

data = [
    ["Name", "Age"],
    ["Bhakti", 20],
    ["Diva", 21],
    ["Priya", 20]
]

# Write data
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Read data
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
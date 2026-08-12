import csv

#csv reader class

with open("testcsv.csv","r", newline='') as file:

    rd=csv.reader(file)
    for row in rd:
        print(row)
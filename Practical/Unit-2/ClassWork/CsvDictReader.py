import csv 

#Csv Reader Example

with open("testdictcsv.csv","r") as file:
    rd=csv.DictReader(file)
    for row in rd:
        print(row)
import csv

#Csv Writer Example

with open("testdictcsv.csv","w") as file:

    wr=csv.DictWriter(file,fieldnames=["Name","Age","Gender"])
    wr.writeheader()
    wr.writerow({"Name":"Bhakti","Age":26,"Gender":"Female"})

print("CSV file created successfully")

#csv Write Multiple Rows

data=[
    {"Name":"Bhakti","Age":26,"Gender":"Female"},
    {"Name":"Divya","Age":28,"Gender":"Female"},
    {"Name":"Riya","Age":24,"Gender":"Female"}
]

with open("testdictcsv.csv","w") as file:
    wr=csv.DictWriter(file,fieldnames=["Name","Age","Gender"])

    wr.writeheader()
    wr.writerows(data)
    print("Multiple rows written to CSV file successfully")
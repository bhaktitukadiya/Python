import csv

#csv Writer class

with open("testcsv.csv","w") as file:
    wr=csv.writer(file)
    wr.writerow(["Name","Age","Gender"])
    wr.writerow(["Bhakti",26,"Female"])
    wr.writerow(["Divya",28,"Female"])
print("CSV file created successfully")

#csv Write Multiple Rows

data=[["Bhakti",26,"Female"],
      ["Divya",28,"Female"],
        ["Riya",24,"Female"]]

with open("testcsv.csv","w") as file:
    wr=csv.writer(file)
    wr.writerow(["Name","Age","Gender"])
    wr.writerows(data)
print("CSV file created successfully")
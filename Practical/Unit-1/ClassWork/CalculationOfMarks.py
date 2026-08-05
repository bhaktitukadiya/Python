sub1=int(input("Enter Marks For Subject 1 :"))
sub2=int(input("Enter Marks For Subject 2 :"))
sub3=int(input("Enter Marks For Subject 3 :"))
sub4=int(input("Enter Marks For Subject 4 :"))
sub5=int(input("Enter Marks For Subject 5 :"))

Total=sub1+sub2+sub3+sub4+sub5
print("Total Is : " ,Total)

Per=Total/5
print("Persentage : ",Per)

if(Per<40):
    print("Fail")

if(Per>40 and Per<50):
    print("First Class ")

if(Per>50 and Per<60):
    print("Second Class ")




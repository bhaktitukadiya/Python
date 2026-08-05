def Sem1():

    print("\n_________Enter Marks For Subjects Of Semester 1_____________")
    
    C=int(input("\nEnter Marks For Language C:"))
    if(C<0 or C>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem1()

    CPrac=int(input("Enter Marks For Language C In Practical :"))
    if(CPrac<0 or CPrac>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only ")
        return Sem1()
    
    Html=int(input("Enter Marks For HTML :"))
    if(Html<0 or Html>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only ")
        return Sem1()
        
    Cf=int(input("Enter Marks For Computer Fundamental :"))
    if(Cf<0 or Cf>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem1()
        
    Eng=int(input("Enter Marks For English  :"))
    if(Eng<0 or Eng>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem1()
        
    Oa=int(input("Enter Marks For Office Automation :"))
    if(Oa<0 or Oa>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem1()
        
    Iks=int(input("Enter Marks For Computer Networkin :"))
    if(Iks<0 or Iks>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only")
        return Sem1()
        
    Total=550

    ObtainMarks=C+CPrac+Html+Cf+Eng+Oa+Iks

    Per=(ObtainMarks/Total)*100

    if(Per>=96.0 and Per<=100.00):
        Grade_Point="10"
        Grade_Latter="O"
    elif(Per>=86.0 and Per<=95.99):
        Grade_Point="9"
        Grade_Latter="A+"
    elif(Per>=76.0 and Per<=85.99):
        Grade_Point="8"
        Grade_Latter="A"
    elif(Per>=66.0 and Per<=75.99):
        Grade_Point="7"
        Grade_Latter="B+"
    elif(Per>=56.0 and Per<=65.99):
        Grade_Point="6"
        Grade_Latter="B"
    elif(Per>=46.0 and Per<=55.99):
        Grade_Point="5"
        Grade_Latter="C"
    elif(Per>=36.0 and Per<=45.99):
        Grade_Point="4"
        Grade_Latter="P"
        
    else:
        Grade_Point="0"
        Grade_Latter="F"

    return C,CPrac,Html,Cf,Eng,Oa,Iks,Total,ObtainMarks,Per,Grade_Point,Grade_Latter
        
def Sem2():

    print("\n_________Enter Marks For Subjects Of Semester 2_____________")
    
    Ds=int(input("\nEnter Marks For Data Structure :"))
    if(Ds<0 or Ds>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem2()

    Dsp=int(input("\nEnter Marks For Data Structure (Practical) :"))
    if(Dsp<0 or Dsp>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem2()
    
    Php=int(input("Enter Marks For PHP :"))
    if(Php<0 or Php>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem2()

    Coa=int(input("Enter Marks For Computer Organization and Architecture :"))
    if(Coa<0 or Coa>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem2()

    Eng=int(input("Enter Marks For English  :"))
    if(Eng<0 or Eng>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem2()
        
    Net=int(input("Enter Marks For Office Automation :"))
    if(Net<0 or Net>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem2()
        
    Sports=int(input("Enter Marks For Computer Networkin :"))
    if(Sports<0 or Sports>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only")
        return Sem2()
    

def Sem3():
    print("\n_________Enter Marks For Subjects Of Semester 3_____________")
    
    Cpp=int(input("\nEnter Marks For C++(Theory) :"))
    if(Cpp<0 or Cpp>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem3()

    CppPractical=int(input("\nEnter Marks For C++ (Practical) :"))
    if(CppPractical<0 or CppPractical>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem3()
    
    DBMS1=int(input("Enter Marks For DBMS 1 :"))
    if(DBMS1<0 or DBMS1>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem3()

    Math=int(input("Enter Marks For Mathematics :"))
    if(Math<0 or Math>100):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 100 Only")
        return Sem3()

    Eng=int(input("Enter Marks For English  :"))
    if(Eng<0 or Eng>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem3()
        
    Cms=int(input("Enter Marks For CMS Wordpress :"))
    if(Cms<0 or Cms>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only ")
        return Sem3()
        
    Iks=int(input("Enter Marks For Indian Mythology : "))
    if(Iks<0 or Iks>50):
        print("\n\nMarks Out of Range... Please Enter Marks Between 0 And 50 Only")
        return Sem2()

def Sem4():
    print("Semester 4")

Name=str(input("Enter Student Name :"))
Dept=str(input("Enter Department/College Name :"))
Program=str(input("Enter Name Of Program :"))
SpId=int(input("Enter Student PID :"))



print("\n--------Select Semester-----------")

Choice=int(input("\nSelect Semester Between 1-4 :"))

if(Choice>0 and Choice<5):

    if(Choice==1):
        C,CPrac,Html,Cf,Eng,Oa,Iks,Total,ObtainMarks,Per,Grade_Point,Grade_Latter=Sem1()
        
        
        if(C>=36):
            Status1="CL"
        else:
            Status1="NC"

        if(CPrac>=36):
            Status2="CL"
        else:
            Status2="NC"

        if(Html>=36):
            Status3="CL"
        else:
            Status3="NC"

        if(Cf>=36):
            Status4="CL"
        else:
            Status4="NC"

        if(Eng>=18):
            Status5="CL"
        else:
            Status5="NC"

        if(Oa>=18):
            Status6="CL"
        else:
            Status6="NC"

        if(Iks>=18):
            Status7="CL"
        else:
            Status7="NC"


        print("\n==================== STATEMENT OF MARKS ====================")

        print("Student Name      :",Name)
        print("College Name      :",Dept)
        print("Program           :",Program)
        print("Student PID       :",SpId)

        print("---------------------------------------------------------------------------")
        print("No | Subject                           | Max | Pass  |  Obtain  | Status")
        print("---------------------------------------------------------------------------")

        print("1  | Programming In C (Theory)         | 100 |  36   |",C,"      |",Status1)
        print("2  | Programming In C (Practical)      | 100 |  36   |",CPrac,"      |",Status2)
        print("3  | HTML                              | 100 |  36   |",Html,"      |",Status3)
        print("4  | Computer Fundamental              | 100 |  36   |",Cf,"      |",Status4)
        print("5  | English                           |  50 |  18   |",Eng,"      |",Status5)
        print("6  | Office Automation                 |  50 |  18   |",Oa,"      |",Status6)
        print("7  | Indian Knowledge System           |  50 |  18   |",Iks,"      |",Status7)

        print("---------------------------------------------------------------------------")

        print("Total Marks      :",Total)
        print("Obtained Marks   :",ObtainMarks)
        print("Percentage       :",Per,"%")
        print("Grade Point      :",Grade_Point)
        print("Grade Letter     :",Grade_Latter)

        print("===========================================================================")
        
    elif(Choice==2):
        Sem2()
    elif(Choice==3):
        Sem3()
    elif(Choice==4):
        Sem4()

else:
    print("Enter a Semester Between 1-4 Only ")





         

import Moduledemo as m

a=int(input("Enter First Value : "))
b=int(input("Enter Second Value : "))

Choice=input("\nEnter a Choice To Perform Arithmetic Operation (+,-,/,*,%): ")

if(Choice=='+'):
    m.Add(a,b)
elif(Choice=='-'):
    m.Sub(a,b)
elif(Choice=='*'):
    m.Mul(a,b)
elif(Choice=='/'):
    m.Div(a,b)
elif(Choice=='%'):
    m.Mod(a,b)
else:
    print("Enter Valid Choice")

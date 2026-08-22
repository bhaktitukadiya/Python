str1=input("Enter a String :")
rev_str=str1[::-1]
print("original String is : ",str1)
print("Reversed String is : ",rev_str)

if str1==rev_str:
    print("The String is Palindrome")
else:
    print("The String is not Palindrome")
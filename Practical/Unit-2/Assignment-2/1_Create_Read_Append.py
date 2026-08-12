#Create and Write File

file = open("example.txt", "w")
file.write("This is an example text file.\n")
file.close()

#Append to File
file = open("example.txt", "a")
file.write("This is an appended line.\n")
file.close()

#Read File
file = open("example.txt", "r")
content=file.read()
print(content)
file.close()


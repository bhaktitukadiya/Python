# User-defined function
def swap(a, b):
    temp = a
    a = b
    b = temp
    return a, b

num1 = 10
num2 = 20

print("Before swapping:")
print("num1 =", num1)
print("num2 =", num2)

num1, num2 = swap(num1, num2)

print("After swapping:")
print("num1 =", num1)
print("num2 =", num2)

a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

if a >= b and a >= c:
    print("Greatest =", a)
elif b >= a and b >= c:
    print("Greatest =", b)
else:
    print("Greatest =", c)

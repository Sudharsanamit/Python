n=5
print("using 2 loop")

for i in range(n):
    for j in reversed(range(n-i)):
        print("*",end=" ")
    print(" ")

print("using 2 loop method 2")

for i in range(n, 0, -1):
    for j in range(i):
        print("*",end=" ")
    print(" ")

print("using 1 loop")

for i in range(n, 0, -1):
    print("* "*i)
print(" ")

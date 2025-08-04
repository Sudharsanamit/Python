n = 5
print("using 2 loop")
for i in range (n):
    for j in range(i+1):
        print("*",end=" ")
    print(" ")

print("using 1 loop")

for i in range(1,n+1):
    print("* "*i)

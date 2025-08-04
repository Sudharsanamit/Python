# * * * * *
# *       *
# *       *
# *       *
# * * * * *


n = 5

for i in range(n):
    for j in range(n):
        if j==n-1 or j==0 or i==n-1 or i==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print(" ")

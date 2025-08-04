print('using double loop')

n = 4
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print(" ")

print('\n----using single loop---')

for i in range(n):
    print("* "*n)




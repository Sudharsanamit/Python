li=['hi','bro']
for i in range(len(li)):
    print(li[i])

print(li)
print("----------------------------------------")

li=[10,20,30,40]
for num in li:
    print(num)

print("----------------------------------------")

text="sudharsanam"
for char in text:
    print(char)

'''------------------------'''
data = {'name': 'Sudhar', 'age': 57}

for key in data:
    print(key)

for value in data.values():
    print(value)

for key, value in data.items():
    print(key, value)

'''------------------------'''


# Useful to get index and value.

names = ['Raj', 'Kiran', 'Anu']
for index, name in enumerate(names):
    print(index, name)

'''------------------------'''

for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")

#If the loop breaks, the else block is not executed.





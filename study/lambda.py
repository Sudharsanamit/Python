add = lambda a,b:a+b
print(add(6,6))

""" == === ============= ======-====================="""


square=lambda x:x**2
print(square(5))

""" == === ============= ======-====================="""

li=[1,2,3,4,5]
even =list(filter(lambda x:x%2==0,li))
print(even)

""" == === ============= ======-====================="""

students = [('John', 90), ('Daisy', 82), ('Mike', 95)]

sort=sorted(students,key=lambda x:x[1])
print(sort)
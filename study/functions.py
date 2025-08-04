def greeting():
    print("hi_bro")
greeting()

"""--------------"""
def call():
    return "hi_bro"
print(call())

"""-------------"""

def show():
    a=1
    b=2
    return a,b
n1,n2 = show()
print(n1+n2)

"""----------------"""
def mul(a,b):
    return a*b
print(mul(3,5))

""" ---------------"""

def sub(a,b):
    return a-b
def calculate(func,a,b):
    print(func(a,b))
calculate(sub,7,5)

""'''--------------------------'''

def sub(a,b):
    return a-b
def calculate(func,a,b):
    return func(a, b)

print(calculate(sub,7,5))

'''--------------------------'''

def my_append(my_list):
    my_list.append(2)

li=[1,2,3,4]
my_append(li)
print(li)

'''--------------------------'''
"""multiple input at a single argument"""
def name(*li):
    print(li)
name('a','s','d','f','f','h')

'''------------------------'''
def arbitrary(**detail):
    print(detail)
arbitrary(name='sudhar',age=57)

'''------------------------'''
def arbitrary(**detail):
    for key,value in detail.items():
        print(key,value)
arbitrary(name='sudhar',age=57)



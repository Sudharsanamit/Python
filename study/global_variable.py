


x=10
print(x)

def my_func():
    global x       #make it has local inside local function """
    x=5
    print(x)

my_func()
print(x)
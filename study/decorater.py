def decorater(func):
    def wrapper():
        print("before function ")
        func()
        print("after function ")
    return wrapper

@decorater
def say_hello():
    print("FROM HELLO")

say_hello()

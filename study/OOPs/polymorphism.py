""" compile time """
print("--------compile time polymorphism-----------")

'''compile time'''
class add:
    # def sum(self,a,b):
    #     return a+b
    # def sum(self,a,b,c=0):
    #     return a+b+c
    def sum(self,a,b,c=0,d=0):
        return a+b+c+d

# OR

class addition:
    def sum(self,*arg):
        ans=0
        for i in arg:
            ans += i
        return ans

add=add()
add2=addition()

print(add.sum(3,4,5))

print(add2.sum(1,2,3,4,5,6,7,8,9,8,7))

print("--------run time polymorphism-----------")
'''run time polymorphism'''
# Method Overriding happens when a child class (subclass) defines a method with
# the same name as a method in its parent class.
# The child class method replaces (overrides) the parent class method when called from
# the child.
# This is part of Polymorphism (many forms).


class father:
    def __init__(self):
        print("father constructor")
    def show(self):
        print("from father")

    def see(self):
        print("from father")

class child(father):
    def __init__(self):
        print("child constructor")

    def show(self, name):
        print("from child",name)

print("----call by child")

c = child()
c.show('hi_bro')
c.see()
print("----call by father")
f=father()
f.show()



# Inheritance allows a class (child / subclass) to use properties
# & methods of another class (parent / superclass).
#
# It promotes code reusability and polymorphism.
#

"""
Single → Parent → Child

Multiple → Child ← Parent1 + Parent2 { class Child(Father, Mother): }

Multilevel → Grandparent → Parent → Child

Hierarchical → One Parent → Multiple Children

Hybrid → Combination of above"""

# single inheritence
class father:
    def bike(self):
        print("from father")
class son(father):
    def car(self):
        print("from son")
class dau(father):
    def cycle(self):
        print("from daughter")


s=son()
d=dau()
s.bike()
d.bike()

# 2️⃣ Multilevel Inheritance

class Grandparent:
    def home(self):
        print("Owns house")

class Parent(Grandparent):
    def car(self):
        print("Owns car")

class Child(Parent):
    def bike(self):
        print("Owns bike")

c = Child()
c.home()
c.car()
c.bike()

# 3️⃣ Hierarchical Inheritance
class Parent:
    def money(self):
        print("Parent has money")

class Son(Parent):
    def play(self):
        print("Son plays")

class Daughter(Parent):
    def study(self):
        print("Daughter studies")

s = Son()
d = Daughter()
s.money()
d.money()

# 5️⃣ Hybrid Inheritance
# Combination of more than one type (e.g., multilevel + multiple).

class A:
    def a(self):
        print("A class")

class B(A):
    def b(self):
        print("B class")

class C(A):
    def c(self):
        print("C class")

class D(B, C):  # hybrid (multiple + multilevel)
    def d(self):
        print("D class")

obj = D()
obj.a()
obj.b()
obj.c()
obj.d()

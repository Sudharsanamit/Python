"""abstraction ,means it hide the code but we can call from the child methods

but encapsulation is unit of combined code
to access that we need to dirctly access with the key value
ChatGPT said:

Yes bro ✅ you got the core idea, let me polish it a bit so it becomes crystal clear for you (and good enough to explain in an exam/interview).

🔹 Abstraction

What it does: Hides the implementation details (code) and only exposes the functionality.

How: You define abstract methods in a parent (abstract) class → the child must implement them.

Use case: You can call the method from the child class without knowing the inner working.

👉 Your words (improved):
“Abstraction hides the code (implementation), but we can call and use it through child methods.”

Example"""
from abc import ABC, abstractmethod

class Shape(ABC):   # Abstract class
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):  # Implementation hidden from user
        return 3.14 * self.r * self.r

# User just calls area() without worrying about the formula
c = Circle(5)
print("Circle Area:", c.area())
"""
🔹 Encapsulation

What it does: Wraps variables + methods into a unit (class) and controls direct access using keys (methods/getters-setters).

How: Private/protected variables (_, __) + methods to access them.

Use case: To protect data and only allow controlled access.

👉 Your words (improved):
“Encapsulation is combining data and methods into a unit (class). To access private data, we need to go through a ‘key’ (methods) instead of direct access.”

Example"""
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # private

    def deposit(self, amount):
        self.__balance += amount   # controlled access

    def get_balance(self):
        return self.__balance      # key to access data

acc = BankAccount(1000)
acc.deposit(500)
print("Balance:", acc.get_balance())   # ✅ key used
# print(acc.__balance)  # ❌ direct access not allowe
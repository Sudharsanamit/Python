class bank:
    def __init__(self,fname,age):
        self.name=fname
        self.age=age

    def loan(self):
        print(f"{self.name} enters using aadhar {self.age}")

    def acc(self):
        print(f"{self.name} account opend in the {self:age} ")

Bank =bank('sudharsanam',34)
Bank.loan()
Bank.acc()


class main:
    def __init__(self):
        print("from constructor")

m=main()

'''call like a function '''
class main:
    def __init__(self):
        print("from constructor")

    def __call__(self):
        print("call like a function ")
m = main()
m()



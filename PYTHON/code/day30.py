# class ecosystem:
#     a="python "
#     def m1(self):
#         print("inside method   ",ecosystem.a)
#     def m2(self):
#         print("inside mettho2",  ecosystem.a)
# obj=ecosystem()
# print("outside  class   ",ecosystem.a)
# obj.m1()
# obj.m2()



# class eco:
#     _a="python "
#     def m1(self):
#         print("inside method   ",eco._a)
#     def m2(self):
#         print("inside mettho2",  eco._a)

# class system(eco):
#     def m3(self):
#         print("sub class ",eco._a)

# s=system()
# s.m3()
# s.m1()




# class eco:
#     __a="python "
#     def __m1(self):
#         print("inside method   ",eco.__a)
#     def m2(self):
#         print("inside mettho2",  eco.__a)

# e=eco()
# print("outside of class ", eco._eco__a)
# e._eco__m1()

from abc import ABC,abstractmethod
class bank(ABC):
    amount=10000
    @abstractmethod
    def withdraw(self):
        a=int(input("Enter pin num  :-- "))
        if a==1234:
            am=int(input("Enter your amount :-- "))
            if bank.amount<am:
                print("insuffient balence ")
            else:
                print("withdwal  successfully  ",am)
        else:
            print("incorrect possword ")

class atm(bank):
    def withdraw(self):
       return super().withdraw()

a=atm()
a.withdraw()
# b=bank()
# b.withdraw()

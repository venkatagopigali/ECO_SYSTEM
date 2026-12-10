# class ecosystem:
#     # b=10
#     def values(self,a):
#         self.a=a
#         print(self.a)
#     def display(self):
#         print(self.a)
# obj=ecosystem()
# obj.values(10)
# obj.display()


# class ecosystem:
#     def m1(self):
#         print("write your logic ")

# c=ecosystem()
# c.m1()

# class c2:
#     def m2(self):
#         print("hello")
# class c3(c2):
#     def m3(self):
#         super().m2()
#         print("instance method ")

# obj=c3()
# obj.m3()



# class phone:
#     password=123456
#     user='gopi'

#     @classmethod               # decorator 
#     def lock(cls):
#         cls.password=987650
#         cls.user='venkat'
#         print(cls.password,cls.user)

# p=phone()
# p.lock()

# class phone:
#     @staticmethod
#     def add(a,b):
#         print(a+b)

# p=phone()
# p.add(10,20)


class iphone1:
    def security(self):
        print("red wall")
        print("fireline")
        print("security")
    def cam(self):
        print('50px')
    def height(self):
        print("10cm")


class iphone2(iphone1):
    def security(self):
        super().security()
    def cam(self):
        print('100px')
    def height(self):
        print("10cm")   

i=iphone1()
i.security()
i.cam()
i.height()
# def add(a,b):
#     print(a+b)
# add(10,20)    # 30   # add
# add('eco','system')   # ecosystem   # concat
# add('10','20')      # 1020

# class dog:
#     def sound(self):
#         print("bow bow bow ")

# class cat:
#     def sound(self):
#         print("meow meow ")

# class duck:
#     def sound(self):
#         print("quak quak ")


# def animal(a):
#     return a.sound()
# animal(dog())
# animal(cat())
# animal(duck())
# c=cat()
# c.sound()
# d=dog()
# d.sound()
# u=duck()
# u.sound()


# class cal:
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c=0):
#         print(a+b+c)
#     def add(self,a,b,c=0,d=0):
#         print(a+b+c+d)

# c=cal()
# c.add(10,20,40)

# a=10         
# a=20
# print(a)

# class cal:
#     def add(self,*a):
#         m=1
#         for i in a:
#             m=m*i
#         print(m)

# c=cal()
# c.add(10)
# c.add(10,20,40)
# c.add(10,0,30,40,50,60)


# class cal:
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b):
#         print(a*b)
#     def add(self,a,b):
#         print(a-b)
# c=cal()
# c.add(10,20)


# print(10+20)
# print((10).__mul__(20))

# class cal:
#     def __init__(self,a):
#         self.a=a
#     def __add__(self,other):
#         return self.a**other.a
#     def __sub__(self,other):
#         return self.a-other.a
#     def __le__(self,other):
#         return self.a*other.a

# c1=cal(10)
# c2=cal(4)
# print(c1+c2)
# print(c1<=c2)
# print(c1-c2)
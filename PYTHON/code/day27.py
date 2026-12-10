# class parent:
#     def height(self):
#         print("5'7  feet ")
#     def color(self):
#         print("white   ")
#     def weight(self):
#         print("60     ")

# class child(parent):
#     def hobbies(self):
#         print("playing games ")
#     def cricket(self):
#         print("criket playing ")

# # c=child()
# # c.hobbies()
# # c.color()
# # c.weight()

# p=parent()
# p.cricket()


# class phone:
#     def photos(self):
#         print("[photo album]")
#     def drive(self):
#         print("files ")
#     def audio(self):
#         print("Music file")

# class laptop(phone):
#     def cdrive(self):
#         print("files ")

# l=laptop()
# l.audio()
# l.drive()
# l.cdrive()


# class grandparent:
#     def height(self,a):
#         print(a," feet ")
#     def color(self,c):
#         print(c)
# class parent(grandparent):
#     def weight(self,w):
#         print(w," kgs ")
#     def hobbies(self,h):
#         print(h)
# class child(parent):
#     def books(self):
#         print("reading ")

# c=child()
# c.hobbies("reading books ")
# c.color("black")

# class meta:
#     def chat(self):
#         print("sending messages")
#     def status(self):
#         print("set a vedio")
#     def call(self):
#         print("calling   ........")


# class whatsapp(meta):
#     def community(self):
#         print("community ")
#     def profile(self):
#         print("set a pic")

# class whatsappbussiness(whatsapp):
#     def available_time(self):
#         print("set available time ")


# wb=whatsappbussiness()
# wb.community()
# wb.chat()



# class father:
#     def height(self):
#         print("5'7 feet ")
#     def color(self):
#         print("black")

# class mother:
#     def color(self):
#         print("white")
#     def hobbies(self):
#         print("cooking    ")

# class child(father,mother):
#     def cricket(self):
#         print("playing cricket ")

# c=child()
# c.hobbies()
# c.height()
# c.color()
# print(child.mro())
# print(child.__mro__)



class USA:
    def articals123(self):
        print("take some rules from usa")
class Pakistan:
    def article456(self):
        print("take some ruls from pak")
class rassia:
    def article678(self):
        print("take some rules")

class india(USA,rassia,Pakistan):
    def articals123(self):
        super().articals123()
        print("New rules ")


o=india()
o.articals123()
# print(india.mro())

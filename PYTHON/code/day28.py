# class parent:
#     def height(self):
#         print("6 feet")
#     def color(self):
#         print("white")
#     def hobbies(self):
#         print("watching tv")

# class child1(parent):
#     def profission(self):
#         print("Police   ")

# class child2(parent):
#     def weight(self):
#         print("70 kgs")

# class child3(parent):
#     def hobbie(self):
#         print("playing games ")

# c=child1()
# c.profission()
# c.color()
# c.weight()


# class meta:
#     def chatting(self):
#         print("messages   ")
#     def calling(self):
#         print("callinggg")
#     def story(self):
#         print("send a vedio ")

# class whatsapp(meta):
#     def community(self):
#         print("channels")

# class instagram(meta):
#     def reels(self):
#         print("reel scrolling ")

# class facebook(meta):
#     def long_vedio():
#         print("long vedios ")

# w=whatsapp()
# w.community()
# w.calling()
# w.chatting()
# w.story()
# w.reels()


class meta:
    def chatting(self):
        print("messages   ")
    def calling(self):
        print("callinggg")
    def story(self):
        print("send a vedio ")

class whatsapp(meta):
    def community(self):
        print("channels")

class telegram(meta):
    def avaiable_time(self):
        print("set available time ")

class whatsappbussiness(whatsapp,telegram):
    pass


w=whatsappbussiness()
w.calling()
w.community()
w.avaiable_time()
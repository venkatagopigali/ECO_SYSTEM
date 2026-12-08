# def anagram(a,b):
#     if len(a)!=len(b):
#         print("Not a anagram")
#     else:
#         c=0                              # c=3
#         for i in a:                      #i=n
#             if a.count(i)==b.count(i):   # 1 1
#                 c=c+1                     # 2+1
#     if len(a)==c:
#         print("Anagram ")
#     else:
#         print("not a anagram")


# anagram("ram","mar")

# a="listen"
# b="silent"
# l1=[]
# l2=[]
# s1=""
# s2=""
# for i in a:
#     l1.append(ord(i))
# for i in b:
#     l2.append(ord(i))
# for j in range(len(l1)):
#     for i in range(len(l1)-1):
#         if l1[i]>l1[i+1]:
#             l1[i],l1[i+1]=l1[i+1],l1[i]
# for j in range(len(l2)):
#     for i in range(len(l2)-1):
#         if l2[i]>l2[i+1]:
#             l2[i],l2[i+1]=l2[i+1],l2[i]
# for j in l1:
#     s1=s1+chr(j)
# for k in l2:
#     s2=s2+chr(k)
# if s1==s2:
#     print("anagram")
# else:
#     print("not a anagram")


# l=[108, 105, 115, 116, 101, 110]
# # [101, 105, 108, 110, 115, 116]
# for j in range(len(l)):
#     for i in range(len(l)-1):
#         if l[i]>l[i+1]:
#             l[i],l[i+1]=l[i+1],l[i]
# print(l)



# a="pyhtonpyththththt"
# d={}
# for i in a:
#     d[i]=a.count(i)    #  d['l']=1
# print(d)

# a=[1,2,3,4]
# c=0
# for i in range(len(a)):              
#     for j in range(i+1,len(a)):  
#         c=c+1
# if c>0:
#     print(c)
# else:
#     print("-1")


# def hello():
#     print("Hi")
# hello()


def hell():
    return 5
print(hell()*5)
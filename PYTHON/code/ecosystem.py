def eco(a):
    c=0            
    for i in a:
        c=c+1      
    print(c)



def even_or_odd(l):
    e=[]
    o=[]
    for i in l:
        if i%2==0:
            e.append(i)
        else:
            o.append(i)
    print(e)
    print(o)


def int_float(l):
    i1=[]
    f=[]
    for i in l:
        if type(i)==int:
            i1.append(i)
        else:
            f.append(i)
    print(i1)
    print(f)

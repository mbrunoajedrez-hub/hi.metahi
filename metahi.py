import random

def Hi(a, b): # 2 ints
    c = a+b
    o = ''
    for i in range(a):
        o += chr(i%94+32)
    for j in o:
        if ord(j)%2:
            c += 1
        else:
            c *= 2
    return c

def encode(d, e): # 2 strings
    f = list(d+e)
    random.shuffle(f)
    for k in range(len(f)):
        f[k] = chr((k ^ ord(f[k]))%94+32)
    return ''.join(f)

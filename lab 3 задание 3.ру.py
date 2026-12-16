from math import *
xb= float(input("Xbeg="))
xe= float(input("Xeng="))
dx= float(input("Dx="))
eps= float(input("Eps="))
print("+--------+---------+-----+")
print("I    X    I    Y   I  N  I")
print("+--------+---------+-----+")
xt= xb
while xt <= xe:
    an=1.0
    n=0
    y=an
    while True :
        k = xt / (n+1)
        an= an * k
        y= y + an
        n= n + 1
        if abs(an) < eps:
            break
        print (f"I{xt:7.2f} I {y:7.3f} I{n:3d} I")
        xt=xt+dx
print("+--------+---------+-----+")

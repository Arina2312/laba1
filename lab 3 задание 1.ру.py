from math import *
print ("ВВедите Xbeg,Xend и Dx")
xb=float(input("Xbeg="))
xe=float(input("Xeng="))
dx=float(input("Dx="))
print("Xbeg={0:7.2f} Xend={1:7.2f}".format (xb,xe))
xt=xb
print("+---------+---------+")
print("I   X     I    Y    I")
print("+---------+---------+")
while xt <=xe:
    if-9 <= xt <=-5:
        y=2-sqrt(4-(xt+7)**2)
    elif -5 <xt <=-4:
        y=2
    elif -4 <xt <=0:
        y=-0.5*xt
    elif 0 < xt <=pi:
        y=sin(xt)
    elif pi <xt<=5:
        y=xt-pi
    else:
        y=0
print("I{0:7.2f} I{1:7.2f}I".format(xt,y))
xt+=dx
print("+---------+---------+")  

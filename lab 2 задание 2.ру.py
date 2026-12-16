R=float (input("Введите R:"))
x=float (input("Введите X:"))
y=float (input("Введите Y:"))
if (-R<=x<=R) and (-R<= y <=R)and(x*y>=0):
    print("Точка попадает в область")
else:
    print("Точка не попадает в область")  

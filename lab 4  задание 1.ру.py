from random import randint
n = int(input("N="))
a = [randint (-3,3) for _ in
range (n)]
print ("Начало:", a)

p = 1
for i in range (1, n , 2):
    p *= a[i]
z= [i for i in range (n) if a [i] == 0]
s= sum (a[z[0]+1:z[-1]]) if len (z) > 1 else 0
a = [x for x in a if x >= 0]+[x for x in a if x < 0]
print ("Конец:",a)
print ("Произв:", p , "Сумма:", s)

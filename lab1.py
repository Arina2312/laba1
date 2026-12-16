from math import sin,cos
try:
    a=float(input("Введите значение alpha (в радианах):"))
    numerator= sin(2*a)+sin(5*a)-sin(3*a)
    denominator=cos(a)+1-2*sin(2*a)**2
    z1=numerator/denominator
    z2=2*sin(a)
    print("Результат")
    print("z1={0:.4f}".format(z1))
    print("z2={0:.4f}".format(z2))
except ValueError:
    print("Ошибка: нужно ввести число!")
except ZeroDivisionError:
    print("Ошибка: деление на ноль. Введите другое значение.")

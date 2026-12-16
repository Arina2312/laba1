import math
print("ВВедите значение функции (Задание 1,вариант 3)")
try:
    x=float(input("ВВедите значение x:"))
    if-9 <=x <-5:
     y=math.sqrt(4-(x+7)**2)
    elif -5 <=x < -4:
     y=math.sqrt(4-(x+4)**2)    
    elif -4 <=x < 0:
     y=-0.5*x
    elif 0 <=x < math.pi:
     y=math.sin(x)
    elif math.pi<=x<=5:
     y=x-math.pi
    else:
     y=None
    if y is not None:
        print(f"Результат:y={y:.4f}")
    else:
        print("Ошибка:x должен находится в диапозоне от -9 до 5")
    except ValueError:
        print("Ошибка:нужно ввести число.") 

    

from random import uniform
print("     X     Y   Res")
print("--------------------")
for i in range(10):
      x=uniform(-1,4)
      y=uniform(-1,10)
      a=x**3-4*x**2+x+6
      b=2*x+2
      if x < 1:
           flag= b <= y <=a 
      else:
          flag= a <= y <= b
      print(f"{x:7.2f} {y:7.2f} {'Yes' if flag else 'No'}")

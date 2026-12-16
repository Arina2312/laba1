from random import randint

def cols0(m):
    return sum(0 in c for c in zip(*m))
def maxser(m):
    best, num = 0, 1
    for i, r in enumerate(m):
        k = 1
        for j in range(1, len(r)):
            k = k + 1 if r [j] == r[j-1] else 1
            if k > best:
               best,num = k, i + 1
    return num
r = int(input("Строк:"))
c = int(input("Столбцов:"))
m = [[randint (- 1,1) for _ in
range (c)] for _ in range (r)]
print(*m,sep="\n")
print("Столбцов с 0:", cols0(m))
print("Строка:",maxser(m))

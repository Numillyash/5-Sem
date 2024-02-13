import time
import random

def Euqlid(a, b):
    a, b = max(a, b), min(a, b)
    while True:
        if b == 0:
            return a
        if a % b == 0:
            return b
        a, b = b, a % b


def p_1_M(n):
    global base
    global a

    d = Euqlid(a, n)

    if d > 1:
        print("Делитель найден:", d, "a =", a, "\nБаза разложения: все простые числа до", base[-1])
        return

    for i in range(len(base)):
        l = len(str(n)) // len(str(base[i]))
        a = pow(a, pow(base[i], l), n)
    d = Euqlid(a - 1, n)

    if d == 1 or a == 1:
        return -1

    print("База разложения: все простые числа до", base[-1], "размер базы:", len(base))
    print("\nd =", d, "\b, a =", a, "\b, l_i =", l)
    return 1


def p_1(n):
    global a
    start_time = time.time()
    f = open("Base.txt", "r")
    while base[-1] < 1_000:
        base.append(int(f.readline()))
    print("База готова")
    while p_1_M(n) == -1:
        base.append(int(f.readline()))
        print("База мала")
    f.close()

    print("Время:", time.time() - start_time)


def f(x):
    global n
    k = pow(x, 2, n)
    return (k + 5) % n

def po_M(n):
    global a, b, c
    print("n =", n, "\b, f = x^2 + 5, a0 =", a, "\b, b0 =", b, "\n")
    d, i = 1, 0
    print(i, a, b)
    #for i in range(10):
    while d == 1:
        a = f(a)
        b = f(f(b))
        d = Euqlid(abs(a - b), n)

        i += 1
        print(i, a, b, d)

        if 1 < d < n:
            print("\nДелитель найден", d)
            return 0
        if d == n:
            print("\nДелитель не найден")
            return 0



n = 3857119279935042097

base = [2]
a = random.randint(2, n - 2)

p_1(n)

c = 1
a, b = c, c
start_time = time.time()

#po_M(n)

print("\nВремя:", time.time() - start_time, "\n")

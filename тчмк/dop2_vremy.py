from math import factorial
import time

def Vils(p):
    zn = factorial(p-1) % p
    if zn == p - 1:
        print("Test is passed:", zn-p)
    else:
        print("Test is not passed:", zn-p)


print("Enter number:")
n = int(input())
tic = time.perf_counter_ns()
Vils(n)
toc = time.perf_counter_ns()
print(f"Вычисление заняло {toc - tic:0.4f} наносекунд")
print(f"или {(toc - tic)/1000000:0.4f} милисекунд")
print(f"или {(toc - tic)/10050000000:0.4f} секунд")

import sys
import time
import random
import numpy as np
import sympy
import math

def solve_linear_congruence(a, b, m):
    """ Describe all solutions to ax = b  (mod m), or raise ValueError. """
    g = math.gcd(a, m)
    if b % g:
        raise ValueError('No solutions')
    a, b, m = a // g, b // g, m // g
    return pow(a, -1, m) * b % m, m


def print_solutions(a, b, m):
    
    try:
        x, mx = solve_linear_congruence(a, b, m)
    except ValueError:
        #print('No solutions')
        return False,0,0,0,0
    else:       
        
        return x,a,b, m,mx 


def IsPowerSmooth(B, num, size):
    base = [0 for i in range(size)]
    for i in range(size):
        while True:
            if num % B[i] == 0:
                base[i] += 1
                num //= B[i]
            else:
                break
        if num == 1:
            return True, base
    return False, base

def Base(a, b, p, q):
    B = []
    U = []
    #выбираем базу разложения 
    y=math.exp((math.log1p(p)*math.log1p(math.log1p(p)))**(0.5))    
    with open('primes.txt') as f:
        num=int(f.readline())
        while num<y:        
            B.append(num)
            num=int(f.readline())
    
    #поиск В-гладких
    degrees = []
    a_ui=[]
    while len(degrees) != len(B):
        degree = random.randint(0, p - 1)
        tmp = IsPowerSmooth(B, pow(a, degree, p), len(B))
        if tmp[0]:#если нашли bi 
            if degree in degrees or tmp[1] in U:
                continue
            a_ui.append(pow(a, degree, p)) #само число
            degrees.append(degree)# ui
            U.append(tmp[1]) #разложение


    #решение системы относително х
    aa = sympy.Matrix(U)
    bb = sympy.Matrix(degrees)
    det = int(aa.det())
    ans = 0
    if math.gcd(det, p) == 1:
        ans = pow(det, -1, p) * aa.adjugate() @ bb % p
    else:        
        return False


    #показатель v
    v = 1
    while True:
        tmp = IsPowerSmooth(B, (b ** v) % p, len(B))

        if tmp[0]:
            V = tmp[1]
            break
        v += 1


    x = 0
    tmp = 0
    for i in range(len(B)):
        x += V[i] * ans[i]
        tmp += V[i] * ans[i]
    a1,a2,a3,a4=0,0,0,0
    flag,a1,a2,a3,a4 = print_solutions(v, tmp, q)



    if time.time()-start_time>7200:
        print ("2 hours passed")
        print(f'Solving the congruence: {a1}x = {a2}  (mod {a3})')
        print(f'General solution: x = {flag}  (mod {a4})')
        print ("Base: ", *B)
        print ("Answer for system: ",*ans)
        print ("Ui: ", *degrees)
        print ("a_Ui: ", *a_ui)
        print ("factorization of a^Ui: ")
        for i in range(len(U)):
            print (U[i])
        print("v=",v)
        print('factorization of b^v:', V)
        return True


    if flag is False:
        return False

    else:
        if pow(a, int(flag), p) != b:            
            return False
        print(f'Solving the congruence: {a1}x = {a2}  (mod {a3})')
        print(f'General solution: x = {flag}  (mod {a4})')
        print("Num base elements:", len(B))
        print ("Base: ", *B[0:5], "...." ,*B[len(B)-5:len(B)])
        print ("Answer for system: ",*ans[0:5],"....",*ans[len(ans)-5:len(ans)])
        print ("Ui: ", *degrees[0:5],"....", *degrees[len(degrees)-5:len(degrees)])
        print ("a_Ui: ", *a_ui[0:5],'....',*a_ui[len(a_ui)-5:len(a_ui)])
        print ("factorization of a^Ui: ")
        for i in range(5):
            print (U[i])
        print("......................................")
        for i in range(5):
            print (U[len(U)-5+i])    
        print("v=",v)
        print('factorization of b^v:', *V[0:5],"....", *V[len(V)-5:len(V)])
       
        return True



a = 3
b = 43
p =700000821887612608823
q =350000410943806304411

flag = False
start_time = time.time()
while (flag==False):    
    flag = Base(a, b, p, q)



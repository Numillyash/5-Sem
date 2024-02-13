
from random import randint
import time
from sympy import sieve
import numpy

import itertools
import math
n1=1111
n2=10
n3=10
mas=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
mas2=[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
def method3(n):
    sieve = numpy.ones(n // 3 + (n % 6 == 2), dtype=bool)
    for i in range(1, int(n ** 0.5) // 3 + 1):
        if sieve[i]:
            k = 3 * i + 1 | 1
            sieve[k * k // 3::2 * k] = False
            sieve[k * (k - 2 * (i & 1) + 4) // 3::2 * k] = False
    return numpy.r_[2, 3, ((3 * numpy.nonzero(sieve)[0][1:] + 1) | 1)]

p = method3(1000)

def p1_Pollard(n):
    i = 1
    a = randint(2, n-2)
    d = math.gcd(a, n)
    file2.write('Номер: '+ str(i)+'\t|\tБаза:'+ str(p[i])+'\t|\tl_i не вычеслено (первый шаг)')
    file2.write("\n")
    if(d>1):
        return d
    else:
        while(i<len(p)):
            if(i%100==0):
                file2.write("i="+str(i)+"\t"+str(time.time()-start_time2) +str(i))
                file2.write("\n")
            l = int(math.log(n)//math.log(p[i]))
            tmp = int(p[i]**l)
            a = pow(a,  tmp, n)
            d = math.gcd(a-1, n)
            if (i<6):
                file2.write('Номер: '+ str(i)+'\t|\tБаза:'+str(p[i])+'\t|\tl_i = '+str(l))
                file2.write("\n")
            else:
                for j in range(4):
                    mas2[j][0]=mas2[j+1][0]
                    mas2[j][1]=mas2[j+1][1]
                    mas2[j][2]=mas2[j+1][2]                   
                mas2[4][0]=i
                mas2[4][1]=p[i]
                mas2[4][2]=l
                
            i+=1
            if(d>1 and d<n):
                return d
            #if (time.time()-start_time2>10800):
                #return -2
    file2.write("i="+str(i)+"\t"+str(time.time()-start_time2) +str(i))
    file2.write("\n")               
    return -1
    


def po_Pollard(n):
    i=0
    x=randint(0,n-1)
    file.write('Начальное значение:'+str(x))
    file.write("\n")
    file.write('Отображение f(x) = x^2 + 1 (mod n)')
    file.write("\n")
    a = x
    b = x
    d = 1
    while(d != n):
        i+=1
        a = (a**2 + 1)%n #f(a)
        _b = (b**2 + 1)%n
        b = (_b**2 + 1)%n #f(f(b))
        d = math.gcd(a-b, n) #НОД(a-b, n)
        if (i<6):
            file.write("Номер: "+ str(i)+'\t|\ta ='+ str(a)+ '\t|\tb ='+ str(b)+'\t|\td ='+ str(d))
            file.write("\n")  
        if(i%100000000==0):
            file.write("i="+str(i)+"\t"+str(time.time()-start_time) +str(i))
            file.write("\n")
        else:
            for j in range(4):
                mas[j][0]=mas[j+1][0]
                mas[j][1]=mas[j+1][1]
                mas[j][2]=mas[j+1][2]
                mas[j][3]=mas[j+1][3]
            mas[4][0]=i
            mas[4][1]=a
            mas[4][2]=b
            mas[4][3]=d    

        if(d>1 and d<n):
            return d 
        if (time.time()-start_time>10800):
            return -2    
    return -1



#file = open("D:\out.txt", "w")
#file.write("\n") 
#file.write("\n") 
#start_time = time.time()
#result=po_Pollard(n1)
#for j in range (5):
#    file.write("Номер: "+ str(mas[j][0])+'\t|\ta ='+ str(mas[j][1])+ '\t|\tb ='+ str(mas[j][2])+'\t|\td ='+ str(mas[j][3]))
#    file.write("\n")  
#if (result!=-1 and result!=-2):
#    file.write('\nРезультат:'+ str(result)+'\n')
#else:
#    file.write("\nДелитель не найден")    
#end_time = time.time()
#file.write('Время:'+ str(end_time-start_time))
#file.write("\n")
#file.write(str(n1)+"="+str(result)+"*"+str(n1/result))##
#



file2 = open("D:\out2.txt", "w")
start_time2 = time.time()
result=p1_Pollard(n1)
for j in range(5):
    file2.write('Номер: '+ str(mas2[j][0])+'\t|\tБаза:'+str(mas2[j][1])+'\t|\tl_i = '+str(mas2[j][2]))
    file2.write("\n")
if (result!=-1):
    file2.write('\nРезультат:'+ str(result)+'\n')
else:
    file2.write("\nДелитель не найден")     
end_time2 = time.time()
file2.write('Время:'+ str(end_time2-start_time2))
file2.write("\n")
file2.write(str(n1)+"="+str(result)+"*"+str(n1/result))#

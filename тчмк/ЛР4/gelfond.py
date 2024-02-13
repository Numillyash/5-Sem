import math
import time
mas=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
def gcdExtended(a, b):
    if a == 0 :
        return b,0,1
    gcd,x1,y1 = gcdExtended(b%a, a)
    x = y1 - (b//a) * x1
    y = x1
    return gcd,x,y

def reverseMod(a, m):
    gcd, x, y = gcdExtended(a, m)
    if gcd == 1:
        return (x % m + m) % m
    else:
        return -1

def Gelfond(a,b,p):
    start_time = time.time()
    s = int(math.sqrt(p//2)) + 1
    s_ = reverseMod(pow(a,s,p), p)
    base = []
    array = []
    print("s =", s, "\ns\' =", s_ )
    print("i\t base[i] a^t(mod p)\t time")
    for i in range(s):
        base.append(b* pow(s_,i, p) % p)
        array.append(pow(a,i,p))
        if i<5:
            print(i, '\t', base[i], '\t', array[i], '\t\t', round(time.time() - start_time, 4))
        else:
            for j in range(4):
                mas[j][0]=mas[j+1][0]
                mas[j][1]=mas[j+1][1]
                mas[j][2]=mas[j+1][2]
                mas[j][3]=mas[j+1][3]
            mas[4][0]=i
            mas[4][1]=base[i]
            mas[4][2]=array[i]
            mas[4][3]=round(time.time() - start_time, 4)
        if time.time()-start_time>7200:  
            print ("2 hours passed")
            break  
    print("-------------------------------------------------------------------------")        
    for j in range(5):
        print(mas[j][0], '\t', mas[j][1], '\t', mas[j][2], '\t\t', mas[j][3])
        if time.time()-start_time>7200:  
            print ("2 hours passed")
            return -1  
    for i in range(s):
        for j in range(s):
            if(base[i]==array[j]):
                return (i*s + j) % p
    return -1

a=7
b=167
p=587

print (Gelfond(a,b,p))
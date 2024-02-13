from random import randint

a1=10001
a2=3761825298247913679289661722018415565571
a3=546948546194420350089877071935702144041
a4=24179639870280341628784391409589155605771272266603196597683002705866577950047121
a=[]
kr1=2810864562635368426005268142616001
kr2=32809426840359564991177172754241
def Ferma(n):
    a=randint(2,n-2)
    b=a
    r=pow(a,n-1,n)
    if r==1:
        return 0,b
    return 1,b    

def Jacobi(a,n):
   symbol = 1
   k = 0
   while (a > 1):
    k = 0
    while (a % 2 == 0):
        a //= 2
        k += 1
   
    if (k % 2 != 0 and n % 8 != 1 and n % 8 != 7):
        symbol *= -1
   
    if a == 1:
        return symbol 
    symbol *= (-1)**((n-1)*(a-1)//4)
    a, n = n % a, a
   
   if a == 0:
    symbol = 0
   
   return symbol

def SoloveiStrassen(n):
    a=randint(2,n-2)
    b=a
    r=pow(a,(n-1)//2,n) 
    if r!=1 and r!=n-1:
        print("Нарушено условие r != 1 и r != n-1")
        return 1,b
    s=Jacobi(a,n)
    if r!=s%n:
        print("Нарушено условие, символ Якоби не равен r")
        return 1,b
    return 0,b    

       
def RabinMiller(n):
    r=n-1
    s=0
    while (r%2==0):
        r//=2
        s+=1
    a=randint(2,n-2)
    b=a
    y=pow(a,r,n)
    if (y!=1 and y!=n-1):
        j=1
        while (j<s-1 and y!=n-1):
            y=pow(y,2,n)
            if (y==1):
                print("Нарушено условие: y == 1")
                return 1,b
            j+=1 
        if y!=n-1:
            print ("Нарушено условие y != n-1")
            return 1,b
    return 0,b           

a.append(a1)
#a.append(a2)
#a.append(a3)
#a.append(a4)
#a.append(kr1)
#a.append(kr2)

#Тест Ферма
for j in a:
    osnovania=[]
    print("\n")
    print(">>>Тест Ферма")
    print("Число:", j)

    for i in range(5):
        res, osn=Ferma(j)
        if res==1:
            print("Число n состовное, основание:", osn)
            break
        else:
            osnovania.append(osn)
    else:
        print("Число n , вероятно, простое")
        for i in range(5):
           print("Основание %d    %d"%(i+1,osnovania[i]))

print ("\n\n")

#Тест Соловэя-Штрассена
for j in a:
    osnovania=[]
    print("\n")
    print(">>>Тест Соловэя-Штрассена")
    print("Число:", j)

    for i in range(5):
        res, osn=SoloveiStrassen(j)
        if res==1:
            print("Число n состовное, основание:", osn)
            break
        else:
            osnovania.append(osn)
    else:
        print("Число n , вероятно, простое")
        for i in range(5):
           print("Основание %d    %d"%(i+1,osnovania[i]))

print ("\n\n")

#Тест Рабина-Миллера
for j in a:
    osnovania=[]
    print("\n")
    print(">>>Тест Рабина-Миллера")
    print("Число:", j)

    for i in range(5):
        res, osn=RabinMiller(j)
        if res==1:
            print("Число n состовное, основание:", osn)
            break
        else:
            osnovania.append(osn)
    else:
        print("Число n , вероятно, простое")
        for i in range(5):
           print("Основание %d    %d"%(i+1,osnovania[i]))


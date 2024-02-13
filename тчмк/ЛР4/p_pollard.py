import math
import time
mas=[[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]]
def solve_linear_congruence(a, b, m):
    g = math.gcd(a, m)
    if b % g:
        raise ValueError("No solutions")
    a, b, m = a//g, b//g, m//g
    return pow(a, -1, m) * b % m, m


def print_solutions(a, b, m):
    
    try:
        x, mx = solve_linear_congruence(a, b, m)
    except ValueError:
        print("No solutions")
    else:
        print("x=",x,"mod(",m,")",sep='')
        print ("x=",x,sep='')
        



def func(a,b,p,c, log, log_x):
    if(c < p//2):
        return a*c % p, log + 1, log_x
    else:
        return b*c % p, log, log_x + 1


def p_pollard(a, b, p):
    start_time = time.time()
    u, v = 2,2
    c = ((a**u) * (b**v)) % p
    d = c
    logc_x=v 
    logc=u 
    logd_x=v 
    logd=u 
    i=0
    print("Step\t\t c\t\t log(a,c)\t\t d\t log(a,d)\t\t time")
    print(i, "\t\t", c, "\t\t", logc, "+", logc_x, "*x", "\t\t", d, "\t\t", logd, "+", logd_x, "*x", '\t\t', round(time.time() - start_time, 4))
    i+=1
    while 1:
        c, logc, logc_x = func(a,b,p,c, logc, logc_x)
        d, logd, logd_x  = func(a,b,p,d, logd, logd_x)
        d, logd, logd_x  = func(a,b,p,d, logd, logd_x)
        
        if i<6:
            print(i, "\t\t", c, "\t\t", logc, "+", logc_x, "*x", "\t\t", d, "\t\t", logd, "+", logd_x, "*x", '\t\t', round(time.time() - start_time, 4))
        else:
            for j in range(4):
                mas[j][0]=mas[j+1][0]
                mas[j][1]=mas[j+1][1]
                mas[j][2]=mas[j+1][2] 
                mas[j][3]=mas[j+1][3]
                mas[j][4]=mas[j+1][4]
                mas[j][5]=mas[j+1][5]
                mas[j][6]=mas[j+1][6]
                mas[j][7]=mas[j+1][7]
            mas[4][0]=i
            mas[4][1]=c
            mas[4][2]=logc
            mas[4][3]=logc_x
            mas[4][4]=d
            mas[4][5]=logd
            mas[4][6]=logd_x
            mas[4][7]=round(time.time() - start_time, 4)    

        if(c%p == d%p) or time.time()-start_time>7200:
            print("-------------------------------------------------------------------------")
            for j in range(5):
                print(mas[j][0], "\t\t", mas[j][1], "\t\t", mas[j][2], "+", mas[j][3], "*x", "\t\t", mas[j][4], "\t\t",  mas[j][5], "+", mas[j][6], "*x", '\t\t', mas[j][7])
            print(logc, "+", logc_x, "*x = ",logd, "+", logd_x, "*x","mod(",p//2,")", sep='' )
            if time.time()-start_time<=7200:
                print_solutions(logd_x - logc_x, logc - logd, p//2)
            return
        i+=1


a=10
b=64
p=107

p_pollard(a,b,p)
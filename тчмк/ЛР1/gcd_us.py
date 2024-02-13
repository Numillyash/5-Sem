import time
a = 1001
b = 101
r0,r1,q,i,x0,x1,y0,y1=a,b,0,0,1,0,0,1

start_time=time.time()
stop=r0%r1
while(r1!=0): 
   
    q=r0//r1
   
    x_swap=x1
    x1=x0-q*x_swap
    x0=x_swap

    y_swap=y1
    y1=y0-q*y_swap
    y0=y_swap    

    r_swap=r1
    r1=r0%r_swap
    r0=r_swap

    i+=1
    print("Номер: %d, Q=%d, R=%d, X=%d, Y=%d"%(i,q,r0,x0,y0))

    if (r1>(r0//2)):
        q=r0//r1
        x_swap=x1
        x1=x0-x1
        x0=x_swap

        y_swap=y1
        y1=y0-y1
        y0=y_swap  

        r_swap=r1
        r1=r0-r1
        r0=r_swap
        i+=1
        print("Номер: %d, Q=%d, R=%d, X=%d, Y=%d"%(i,q,r0,x0,y0))

end_time=time.time()

print("Результат: D=%d, X=%d, Y=%d"%(r0,x0,y0))   
print ("Время:" , 1000*(end_time-start_time), "мс")

print("ax+by=",a*x0+b*y0)
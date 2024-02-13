import time
a = 46782690586766577989656642454696212276757716559348272381399459346885285108465779
b = 16250670998304253983578957170562211656057236308494320454839436770706156570580733
g,u,v,i,x0,x1,y0,y1,=1,0,0,1,1,0,0,1
start_time=time.time()
while (a%2==0 and b%2==0):
    a//=2
    b//=2
    g*=2
    i+=1
    u,v=a,b
u,v=a,b
while (u!=0):
    while (u%2==0 and u!=0):
        u//=2
        if (x0%2 == 0 and y0%2 == 0):
                x0//=2
                y0//=2
        else:
                x0 = (x0 + b)//2 
                y0 = (y0 - a)//2
    while (v%2==0):
        v//=2
        if (x1%2 == 0 and y1%2 == 0):
                x1//=2
                y1//=2
        else:
                x1 = (x1 + b)//2
                y1 = (y1 - a)//2
    if (u>=v):
        u-=v
        x0-=x1
        y0-=y1
    else:
        v-=u
        x1-=x0
        y1-=y0 
    print("Номер: %d, U=%d, V=%d, X=%d, Y=%d"%(i,u,v,x1,y1))   
    i+=1        
d=g*v
end_time=time.time()
print("Результат: D=%d, X=%d, Y=%d"%(d,x1,y1))   
print ("Время:" , 1000*(end_time-start_time), "мс")
print("ax+by=",a*x1+b*y1)


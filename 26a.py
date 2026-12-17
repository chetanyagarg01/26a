def almprm(n): 
    a=0
    for d in range(2,n+1): 
        if n%d==0:
            a+=1
            while n%d==0: 
                n//=d
    return a==2 


n=int(input())
b=0 
for i in range (1,n+1): 
    if almprm(i): 
        b+=1 
print(b)

n=int(input("enter n value : "))
a=[0]*n
a[0]=0
a[1]=1
i=1
while(i<len(a)):
    a[i]=a[i-1]+a[i-2]
    i+=1

print(a)
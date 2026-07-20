a=[1,2,3,4,5,6,7,8,9]
x=20
for i in range(0,len(a)-1+1):
    j=i+1
    k=len(a)-1
    while(j<k):
        if a[i]+a[j]+a[k]==x:
            print(a[i],a[j],a[k])
            break
        elif a[i]+a[j]+a[k]<x:
            j+=1
        else:
            k-=1

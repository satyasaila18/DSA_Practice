a=[0,0,0,1,2,3,4,5,6,7,8,9,10]
x=10
for i in range(0,len(a)):
    for j in range(i+1,len(a)):
        k=j+1
        l=len(a)-1
        while (k<l):
            if a[i]+a[j]+a[k]+a[l]==x:
                print(a[i],a[j],a[k],a[l])
                break
            elif a[i]+a[j]+a[k]+a[l]<x:
                k+=1
            else:
                l-=1
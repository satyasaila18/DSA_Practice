a=[1,2,3,4,5,6,7,8,9]
i=0
j=len(a)-1
x=10
while(i<j):
    if a[i]+a[j]==x:
        print(a[i],a[j])
        break
    elif a[i]+a[j]<x:
        i+=1
    else:
        j+=1
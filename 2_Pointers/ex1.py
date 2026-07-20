#sorting 
def Sort(a):
    for i in range(0,len(a)-1+1):
        for j in range(i+1,len(a)):
            if a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
    return a

arr=list(map(int,input("enter elements with spaces separated : ").split()))
res=Sort(arr)
print(res)

# two pointers sum
def twoSum(a,x,i,j):
    while(i<j):
        if a[i]+a[j]==x:
            print(a[i],a[j])
            break
        elif a[i]+a[j]<x:
            i+=1
        else:
            j-=1
    return a[i],a[j]

x=int(input("enter target sum : "))
sum=twoSum(res,x,0,len(res)-1)
print(sum)

    

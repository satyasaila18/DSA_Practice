# a=[1,2,3,4,5,6,70,90,100]
# b=[-1,0,33,55,88,100,999,1000,1001,1002]

# merging method that we use to merge and sort to different sorted arrays
a=list(map(int,input("enter array A elements in Sorted order with spaces separated : ").split()))
b=list(map(int,input("enter array B elements in Sorted order with spaces separated : ").split()))
c=[0]*(len(a)+len(b)) #to get the length of len(a)+len(b)
i=0  # for a
j=0  # for b
k=0  # for c (storing final elements)
while (i<=len(a)-1 and j<=len(b)-1):
    if a[i]<b[j]:
        c[k]=a[i]
        k+=1
        i+=1
    else:
        c[k]=b[j]
        k+=1
        j+=1

#if array b got exhausted first
while i<=len(a)-1:
    c[k]=a[i]
    k+=1
    i+=1

# if array a got exhausted first
while j<=len(b)-1:
    c[k]=b[j]
    k+=1
    j+=1

print(c)
print(c)
def quicksort(a,l,r):
    if(l<r):
        x=partition(a,l,r)
        quicksort(a,l,x-1)
        quicksort(a,x+1,r)
def partition(a,left,right):
    i=left-1
    j=left
    pivot=a[right]
    while(j<=right-1):
        if a[j]<pivot:
            i+=1
            a[i],a[j]=a[j],a[i]
        j+=1
    i+=1
    a[i],a[j]=a[j],a[i]

    return i

a=[290,2,1,0,11,222,4,0]
quicksort(a,0,len(a)-1)
print(a)


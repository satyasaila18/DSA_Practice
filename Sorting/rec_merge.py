# sorting of a single array that containing two sub arrays which are sorted

def mergesort(a,left,right):
    if(left<right):
        mid=(left+right)//2
        mergesort(a,left,mid)
        mergesort(a,mid+1,right)
        merge(a,left,mid,right)


def merge(a,left,mid,right):
    c=[0]*(right-left+1)
    i=left
    j=mid+1
    k=0
    while ( i<=mid and j<=right):
        if a[i]<a[j]:
            c[k]=a[i]
            k+=1
            i+=1
        else:
            c[k]=a[j]
            k+=1
            j+=1
    while(i<=mid):
        c[k]=a[i]
        i+=1
        k+=1
    while(j<=right):
        c[k]=a[j]
        j+=1
        k+=1
    k=0
    i=left
    while(k<len(c)):
        a[i]=c[k]
        i+=1
        k+=1

a=list(map(int,input("Enter arrayy with spaces separated : ").split()))
mergesort(a,0,len(a)-1)
print(a)

# sorting of a single array that containing two sub arrays which are sorted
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
    while(k<=len(c)-1):
        a[i]=c[i]
        i+=1
        k+=1

a=list(map(int,input("Enter arrayy with spaces separated : ").split()))
i=0
j=len(a)-1
mid=(i+j+1)//2
merge(a,i,mid,j)
print(a)

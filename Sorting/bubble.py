a=list(map(int,input("enter the elements with spaces :").split()))
icount=0
jcount=0
for i in range(0,len(a)-1+1,1):
    icount+=1
    for j in range(0,len(a)-2+1,1):
        jcount+=1
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]


print("sorted array: ",a)
print("count of i loop execution",icount)
print("count of j loop execution", jcount)
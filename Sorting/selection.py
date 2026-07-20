a=list(map(int,input("enter elements with spaces : ").split()))
icount=0
jcount=0
for i in range(0,len(a)-1):
    icount+=1
    for j in range(i+1,len(a)):
        jcount+=1
        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]

print(a)
print("i count : ",icount)
print("j count : ",jcount)




a=list(map(int,input("enter elements with spaces : ").split()))

for i in range(0,len(a)-1):

    for j in range(i+1,len(a)):

        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]

print(a)





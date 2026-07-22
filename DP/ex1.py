n=int(input("Enter range: "))
#Natural Numbers
a=[0]*n
a[0]=1
i=1
while(i<len(a)):
    a[i]=a[i-1]+1
    i+=1

print(a)

# Whole Numbers
a[0]=0
i=1
while(i<len(a)):
    a[i]=a[i-1]+1
    i+=1

print(a)

#even numbers
a[0]=2
i=1
while(i<=len(a)-1):
    a[i]=a[i-1]+2
    i+=1
print(a)
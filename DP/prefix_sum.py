a=list(map(int,input("enter elements with spaces separated : ").split()))
psum=[0]*len(a)
psum[0]=a[0]
i=1
while(i<=len(a)-1):
    psum[i]=psum[i-1]+a[i]
    i+=1

print(f'sum of prefixes of givn array {psum}')

#User given sub array prefix sum




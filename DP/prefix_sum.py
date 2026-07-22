a=[1,3,4,2,0,-9,6,10,20]
psum=[0]*len(a)
psum[0]=a[0]
i=1
while(i<=len(a)-1):
    psum[i]=psum[i-1]+a[i]
    i+=1

print(psum)
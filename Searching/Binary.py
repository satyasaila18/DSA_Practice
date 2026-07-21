a=[10,20,30,40,50,60,70,80]
ans="Not Found"
x=30
left=0
right=len(a)-1
while(left<=right):
    mid=(left+right)//2
    if x==a[mid]:
        ans="Found"
        break
    elif x<a[mid]:
        right=mid-1
    else:
        left=mid+1

print(ans)
    
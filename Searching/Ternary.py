a=[10,20,30,40,50,60,70,80,90,100,110,120,130,140,150]
ans="Not Found"
x=90
left=0
right=len(a)-1
while(left<=right):
    mid1=left+((right-left)//3)
    mid2=right-((right-left)//3)
    if (x==a[mid1] or x==a[mid2]):
        ans="Found"
        break
    elif (x<a[mid1]):
        right=mid1-1
    elif(x>a[mid2]):
        left=mid2+1
    else:
        left=mid1+1
        right=mid2-1

print(ans)
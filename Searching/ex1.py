#Sorting 
def sort(a):
    for i in range(0,len(a)-1+1):
        for j in range(i+1,len(a)):
            if a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
    return a


#Binary search
def binary_search(a,x):
    ans="Not Found"
    left=0
    right=len(a)-1
    while(left<=right):
        mid=(left+right)//2
        if x==a[mid]:
            ans="Success"
           
            print(f'{x} is Found at index {mid}')
            break
        elif x<a[mid]:
            right=mid-1
        else:
            left=mid+1
    print(ans)

#Ternary search
def ternary_search(a,x):
    ans="Not Found"
    left=0
    right=len(a)-1
    while(left<=right):
        mid1=left+((right-left)//3)
        mid2=right-((right-left)//3)
        if (x==a[mid1] or x==a[mid2]):
            ans="Success"
            if mid1==0:
                print(f'{x} is Found at index {mid2}')
            else:
                print(f'{x} is Found at index {mid1}')   
            break
        elif (x<a[mid1]):
            right=mid1-1
        elif (x>a[mid2]):
            left=mid2+1
        else:
            left=mid1+1
            right=mid2-1
    print(ans)

arr=list(map(int,input("Enter elements without duplications and spaces separated : ").split()))
res=sort(arr)
print("Sorted Array : ",res)
target=int(input("enter search element: "))
print("________________________________________________________________________")

print("Binary Search : ")
binary_search(res,target)
print("________________________________________________________________________")
print("Ternary Search : ")
ternary_search(res,target)


    

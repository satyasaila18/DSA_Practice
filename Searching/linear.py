a=[10,40,30,2,4,5,10,20,30,10,10]
count=0
x=int(input("enter element to search: "))
for i in a:
    if i==x:
        count+=1
print(f'{x} founded and repeated for {count} times')
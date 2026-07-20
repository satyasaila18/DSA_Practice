#finding length of array is even or odd without using % operation
a=[1,2,3,4,5,8,9]
i=0
j=len(a)-1
while(i<j):
    i+=1
    j-=1
if i==j:
    print("Odd length")
else:
    print("Even length")

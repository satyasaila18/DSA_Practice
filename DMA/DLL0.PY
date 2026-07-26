class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

temp=Node(10)
head=temp
tail=temp
print()
print(temp.data)   #first elemnt
print(temp.left)   #first element prev
print(head)        #address of first elemnt
print(temp.right)   #first element next
print(tail)         #add of last element
 
#Second Node
temp=Node(20)
tail.right=temp
temp.left=tail
tail=temp

print()
print(temp.data) 
print(temp.left)       
print(temp.right) 
print(tail)         

temp=Node(30)
tail.right=temp
temp.left=tail
tail=temp

print()
print(temp.data)
print(temp.left)
print(temp.right)
print(tail)

temp=Node(40)
tail.right=temp
temp.left=tail
tail=temp
print()
print(temp.data)
print(temp.left)
print(temp.right)
print(tail)


#traversing from Head
print("From Left to Right")
x=head
while(x!=None):
    print(x.data)
    x=x.right

print()
#traaversing from Tail
print("From Right to left")
y=tail
while(y!=None):
    print(y.data)
    y=y.left

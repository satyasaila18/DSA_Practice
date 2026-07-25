class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None

temp=Node(10)
head=temp
save=temp


print("------------------Head Node------------------------")
print(temp.prev)
print(temp.data)
print(temp.next)


print("----------------Second Node--------------------------")
second=Node(20)
second.prev=temp.next
second.next=second
print(second.prev)
print(second.data)
print(second.next)

print("----------------Third Node------------------------------------")
third=Node(30)
third.prev=second.next
third.next=third
print(third.prev)
print(third.data)
print(third.next)

print("--------------------Traversing--------------------------------")
temp=head
while(temp!=None):
    print(temp.data)
    temp=temp.next
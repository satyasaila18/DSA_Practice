#Creating Node class
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None

#First Node
head=Node(10)

#Second Node
second=Node(20)

#third Node
third=Node(30)

#linking
head.next=second
second.prev=head
second.next=third
third.prev=second

#Traversing
temp=head

while(temp!=None):
    print(temp.prev)
    print(temp.data)
    print(temp.next)
    print("-------------------")
    temp=temp.next

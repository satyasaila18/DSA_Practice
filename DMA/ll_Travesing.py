class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
#Head Node
temp=Node(10)
head=temp #saving head node
save=temp
print(head.data)



#Second node
second=Node(20)
head.next=second  #linking to first node
print(second.data)

#Third node
third=Node(30)
second.next=third   #linking to second node
print(third.data)

#traversing through linked list
print("-------------------------------------------------------")
temp=head
while(temp!=None):
    print(temp.data)
    print(temp.next)
    temp=temp.next

        
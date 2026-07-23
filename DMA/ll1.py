#Node Class Creation
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#initial stage of head
head=None
#insertion of data in first node
temp=Node(10)
#copiying of temp into head
head=temp
#copying again the initial node address for future
save=head

#inerting 2nd node
temp=Node(20)
head.next=temp
#linkiing the current node to another node
head=head.next

print(head)
print(save)
print(temp)

print(save.data)
print(save.next)

print(head.data)
print(head.next)

print(temp.data)
print(temp.next)


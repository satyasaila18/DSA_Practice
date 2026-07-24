class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

head=None

#first node
temp=Node(10)
head=temp
save=head

#initial Stage
print(temp)
print(head)
print(save)

head.next=temp

head=head.next

print(head)
print(head.next)
print(head.data)

temp=Node(20)
head=temp
head.next=temp
head=head.next

print(head)
print(save)
print(temp)
print(head.next)
print(head.data)


    
    